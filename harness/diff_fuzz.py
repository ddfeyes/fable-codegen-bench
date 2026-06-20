#!/usr/bin/env python3
"""Reference-free differential fuzzer: run two candidate solutions against each other
on thousands of generated inputs from a problem's gen.py, report divergences.
Usage: diff_fuzz.py <solA.py> <solB.py> <problem_dir> <func_name> [seed] [n]
Agreement = (both raise) OR (both return equal). Divergence = anything else.
A tight spec makes divergences = real bugs, not interpretation differences.
"""
import sys, os, json, importlib.util

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def run(fn, args):
    try:
        return ('ok', fn(*args))
    except Exception as e:
        return ('exc', type(e).__name__)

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
    try:
        gen = load(os.path.join(pdir, 'gen.py'), 'gen')
        A = getattr(load(solA, 'A'), func, None)
        B = getattr(load(solB, 'B'), func, None)
    except Exception as e:
        print(json.dumps({"error": f"load failed: {type(e).__name__}: {e}"})); return
    if A is None or B is None:
        print(json.dumps({"error": "missing func", "A_has": A is not None, "B_has": B is not None})); return
    cases = gen.make_cases(seed, n)
    div = []
    for args in cases:
        ra, rb = run(A, args), run(B, args)
        if not agree(ra, rb):
            div.append((args, ra, rb))
    out = {"func": func, "cases": len(cases), "divergences": len(div),
           "examples": [{"input": repr(a)[:120], "A": str(x)[:60], "B": str(y)[:60]} for a, x, y in div[:8]]}
    print(json.dumps(out))

if __name__ == "__main__":
    main()
