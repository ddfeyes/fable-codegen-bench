#!/usr/bin/env python3
"""diff_fuzz with a per-call wall-clock timeout (for interpreters / possible infinite loops).
Usage: diff_fuzz_timeout.py <solA.py> <solB.py> <problem_dir> <func> [seed] [n] [per_call_s]
"""
import sys, os, json, signal, importlib.util

class _TO(Exception):
    pass

def _h(signum, frame):
    raise _TO()

signal.signal(signal.SIGALRM, _h)

def load(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def run(fn, args, t):
    signal.setitimer(signal.ITIMER_REAL, t)
    try:
        v = fn(*args)
        return ('ok', v)
    except _TO:
        return ('exc', 'Timeout')
    except Exception as e:
        return ('exc', type(e).__name__)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)

def agree(ra, rb):
    if ra[0] == 'exc' and rb[0] == 'exc':
        return True
    if ra[0] == 'ok' and rb[0] == 'ok':
        return ra[1] == rb[1]
    return False

def main():
    solA, solB, pdir, func = sys.argv[1:5]
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 12345
    n = int(sys.argv[6]) if len(sys.argv) > 6 else 4000
    t = float(sys.argv[7]) if len(sys.argv) > 7 else 3.0
    try:
        gen = load(os.path.join(pdir, 'gen.py'), 'gen')
        A = getattr(load(solA, 'A'), func, None)
        B = getattr(load(solB, 'B'), func, None)
    except Exception as e:
        print(json.dumps({"error": f"load: {type(e).__name__}: {e}"})); return
    if A is None or B is None:
        print(json.dumps({"error": "missing func", "A": A is not None, "B": B is not None})); return
    div = []
    for args in gen.make_cases(seed, n):
        ra, rb = run(A, args, t), run(B, args, t)
        if not agree(ra, rb):
            div.append((args, ra, rb))
    print(json.dumps({"func": func, "cases": n, "divergences": len(div),
                      "examples": [{"input": repr(a)[:110], "A": str(x)[:55], "B": str(y)[:55]} for a, x, y in div[:8]]}))

if __name__ == "__main__":
    main()
