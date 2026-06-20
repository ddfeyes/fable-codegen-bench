#!/usr/bin/env python3
"""Differential test a candidate parse_json against the stdlib json.loads oracle.
Usage: json_diff.py <solution.py> <problem_dir> [seed] [n]
Type-aware strict equality (bool != int, int != float). Both-raise = agree.
"""
import sys, os, json, importlib.util

def load(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

def strict_eq(a, b):
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        if a.keys() != b.keys():
            return False
        return all(strict_eq(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(strict_eq(x, y) for x, y in zip(a, b))
    if isinstance(a, float):
        return a == b or (a != a and b != b)
    return a == b

def main():
    sol, pdir = sys.argv[1], sys.argv[2]
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 12345
    n = int(sys.argv[4]) if len(sys.argv) > 4 else 4000
    gen = load(os.path.join(pdir, "gen.py"), "gen")
    fn = getattr(load(sol, "cand"), "parse_json", None)
    if fn is None:
        print(json.dumps({"error": "missing parse_json"})); return
    div = []
    cases = gen.make_cases(seed, n)
    for (s,) in cases:
        try:
            ov = json.loads(s); ook = True
        except Exception:
            ook = False
        try:
            cv = fn(s); cok = True
        except Exception:
            cok = False
        if ook != cok:
            div.append((s, f"oracle_ok={ook}", f"cand_ok={cok}"))
        elif ook and not strict_eq(ov, cv):
            div.append((s, f"oracle={ov!r}"[:60], f"cand={cv!r}"[:60]))
    out = {"cases": len(cases), "divergences": len(div),
           "examples": [{"input": repr(s)[:90], "a": x, "b": y} for s, x, y in div[:10]]}
    print(json.dumps(out))

if __name__ == "__main__":
    main()
