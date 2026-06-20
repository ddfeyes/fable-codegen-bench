#!/usr/bin/env python3
"""
fable-codegen-bench — execution-graded code-generation benchmark.

Grade your model's solutions against bundled oracles (no LLM judge, ever):
  - differential : run the candidate against a hidden reference on thousands of
                   seeded random inputs; PASS iff they never diverge.
  - json         : run the candidate parser against the stdlib json.loads oracle.
  - perf         : check correctness on small inputs + correctness AND a time
                   budget on a large input (catches correct-but-too-slow code).

USAGE
  1. For each problem in problems/<id>/spec.md, have your model write a solution
     that defines the function named in the spec. Save it as solutions/<id>.py
     (one file per problem, same <id> as the problem directory).
  2. Run:  python run_bench.py --solutions solutions
     Filter:  python run_bench.py --solutions solutions --problem mini_lisp
     List:    python run_bench.py --list

A problem PASSES only if the candidate is correct on every generated input.
"""
import argparse, json, os, subprocess, sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
HARNESS = os.path.join(ROOT, "harness")
SEED = 2024  # fixed for reproducibility


def load_manifest():
    return json.load(open(os.path.join(ROOT, "bench.json")))


def run_json(cmd):
    """Run a grader subprocess, return its parsed JSON stdout (or {'error':...})."""
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    except subprocess.TimeoutExpired:
        return {"error": "grader_timeout"}
    out = p.stdout.strip().splitlines()
    for line in reversed(out):  # last JSON line
        line = line.strip()
        if line.startswith("{"):
            try:
                return json.loads(line)
            except Exception:
                pass
    return {"error": f"no_json (stderr: {p.stderr.strip()[:160]})"}


def grade(entry, cand):
    pid, oracle, func = entry["id"], entry["oracle"], entry.get("func")
    pdir = os.path.join(ROOT, "problems", pid)
    ref = os.path.join(pdir, "reference.py")
    n = str(entry.get("n", 4000))
    if oracle in ("differential", "differential_timeout"):
        script = "diff_fuzz_timeout.py" if oracle == "differential_timeout" else "diff_fuzz.py"
        cmd = [sys.executable, os.path.join(HARNESS, script),
               cand, ref, pdir, func, str(SEED), n]
        if oracle == "differential_timeout":
            cmd.append(str(entry.get("timeout", 3)))
        d = run_json(cmd)
        ok = "error" not in d and d.get("divergences", 1) == 0
        detail = d.get("error") or f"{d.get('divergences','?')} divergence(s)/{d.get('cases','?')}"
        return ok, detail
    if oracle == "json":
        d = run_json([sys.executable, os.path.join(HARNESS, "json_diff.py"), cand, pdir, str(SEED), n])
        ok = "error" not in d and d.get("divergences", 1) == 0
        return ok, (d.get("error") or f"{d.get('divergences','?')} divergence(s)/{d.get('cases','?')}")
    if oracle == "perf":
        d = run_json([sys.executable, os.path.join(HARNESS, "grade_perf.py"), cand, pdir, str(SEED)])
        ok = bool(d.get("ok"))
        detail = (d.get("err") or
                  f"small={d.get('small_correct')} big={d.get('big_correct')} "
                  f"within_budget={d.get('big_within_budget')} secs={d.get('big_secs','?')}")
        return ok, detail
    return False, f"unknown oracle {oracle}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--solutions", default="solutions", help="dir with <id>.py candidate files")
    ap.add_argument("--problem", help="grade only this problem id")
    ap.add_argument("--list", action="store_true", help="list problems and exit")
    args = ap.parse_args()
    man = load_manifest()
    if args.list:
        for e in man:
            print(f"  {e['id']:20s} {e['category']:18s} oracle={e['oracle']:20s} func={e.get('func','-')}")
        return
    sols = args.solutions if os.path.isabs(args.solutions) else os.path.join(os.getcwd(), args.solutions)
    by_cat = defaultdict(lambda: [0, 0])
    npass = ntot = 0
    print(f"solutions dir: {sols}\n")
    for e in man:
        if args.problem and e["id"] != args.problem:
            continue
        cand = os.path.join(sols, e["id"] + ".py")
        ntot += 1
        by_cat[e["category"]][1] += 1
        if not os.path.exists(cand):
            print(f"  [MISSING] {e['id']:20s} ({e['category']}) — no {e['id']}.py")
            continue
        ok, detail = grade(e, cand)
        if ok:
            npass += 1
            by_cat[e["category"]][0] += 1
        print(f"  [{'PASS' if ok else 'FAIL'}] {e['id']:20s} {e['category']:18s} {detail}")
    print(f"\n=== pass@1 = {npass}/{ntot} = {100*npass/ntot:.1f}% ===" if ntot else "no problems")
    for cat, (p, t) in sorted(by_cat.items()):
        print(f"    {cat:18s} {p}/{t}")


if __name__ == "__main__":
    main()
