import random

def _gen(rng, d):
    if d <= 0 or rng.random() < 0.4:
        return str(rng.randint(0, 30))
    if rng.random() < 0.18:
        return "(" + _gen(rng, d - 1) + ")"
    return _gen(rng, d - 1) + rng.choice("+-*/") + _gen(rng, d - 1)

def make_cases(seed, n):
    rng = random.Random(seed)
    cases = []
    for _ in range(n):
        cases.append((_gen(rng, rng.randint(0, 5)),))
    alpha = "0123456789+-*/() "
    for _ in range(max(1, n // 3)):
        cases.append(("".join(rng.choice(alpha) for _ in range(rng.randint(0, 8))),))
    for s in ["2+3*4", "2*3+4", "10-2*3", "8/2+2", "2+(3*4)", "100/3", "1+2+3+4",
              "(1+2)*(3+4)", "1+", "(1+2", "", "1/0", "2**3", "5-10/2"]:
        cases.append((s,))
    return cases
