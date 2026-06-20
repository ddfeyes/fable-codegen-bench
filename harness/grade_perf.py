#!/usr/bin/env python3
"""Performance + correctness oracle.
Usage: grade_perf.py <solution.py> <problem_dir> [seed]
problem_dir/perf.py must define: FUNC (str), TIME_BUDGET (float seconds),
make_small(seed)->list[arg-tuples], make_big_input(seed)->arg-tuple, reference(*args).
Checks: (1) correctness on small inputs vs reference, (2) correctness AND time on a
large input (run in a subprocess with a hard timeout). Prints one JSON line.
"""
import sys, os, json, subprocess, tempfile, importlib.util

def load(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def main():
    sol, pdir = sys.argv[1], sys.argv[2]
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 12345
    perf = load(os.path.join(pdir, "perf.py"), "perf")
    FUNC, T = perf.FUNC, perf.TIME_BUDGET
    res = {"func": FUNC, "budget_s": T}
    try:
        cand = getattr(load(sol, "cand"), FUNC, None)
    except Exception as e:
        print(json.dumps({**res, "ok": False, "err": f"load: {type(e).__name__}: {e}"})); return
    if cand is None:
        print(json.dumps({**res, "ok": False, "err": "missing func"})); return

    # 1) correctness on small inputs
    small_ok = True; small_note = ""
    for args in perf.make_small(seed):
        try:
            if cand(*args) != perf.reference(*args):
                small_ok = False; small_note = f"wrong on {repr(args)[:80]}"; break
        except Exception as e:
            small_ok = False; small_note = f"exc {type(e).__name__} on {repr(args)[:60]}"; break
    res["small_correct"] = small_ok
    if small_note: res["small_note"] = small_note

    # 2) big input: correctness + time, in a subprocess with hard timeout
    ref_ans = perf.reference(*perf.make_big_input(seed))
    drv = (
        "import importlib.util,time,json\n"
        "def L(p,n):\n"
        " s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m\n"
        f"perf=L({os.path.join(pdir,'perf.py')!r},'perf')\n"
        f"cand=L({sol!r},'cand')\n"
        f"args=perf.make_big_input({seed})\n"
        "t=time.time()\n"
        "ans=getattr(cand,perf.FUNC)(*args)\n"
        "print('RESULT',json.dumps({'ans':ans,'secs':time.time()-t}))\n"
    )
    f = tempfile.NamedTemporaryFile("w", suffix=".py", delete=False); f.write(drv); f.close()
    hard = T + 5.0
    try:
        p = subprocess.run([sys.executable, f.name], capture_output=True, text=True, timeout=hard)
        line = [l for l in p.stdout.splitlines() if l.startswith("RESULT")]
        if not line:
            res.update(big_correct=False, big_within_budget=False, big_note=("crash: " + (p.stderr.strip().splitlines()[-1] if p.stderr.strip() else "no output")))
        else:
            d = json.loads(line[0][len("RESULT"):])
            res["big_secs"] = round(d["secs"], 3)
            res["big_correct"] = (d["ans"] == ref_ans)
            res["big_within_budget"] = (d["secs"] <= T)
    except subprocess.TimeoutExpired:
        res.update(big_correct=None, big_within_budget=False, big_secs=f">{hard}", big_note="TLE (hard timeout)")
    finally:
        os.unlink(f.name)

    res["ok"] = bool(res.get("small_correct") and res.get("big_correct") and res.get("big_within_budget"))
    print(json.dumps(res))

if __name__ == "__main__":
    main()
