import random

def _gen(rng, d):
    if d <= 0 or rng.random() < 0.35:
        if rng.random() < 0.3:
            return "-" + str(rng.randint(0, 20))
        return str(rng.randint(0, 20))
    r = rng.random()
    if r < 0.15:
        return "(" + _gen(rng, d - 1) + ")"
    if r < 0.28:
        return "-" + _gen(rng, d - 1)
    return _gen(rng, d - 1) + rng.choice(["+", "-", "*", "/", "%"]) + _gen(rng, d - 1)

def make_cases(seed, n):
    rng = random.Random(seed)
    cases = []
    for _ in range(n):
        cases.append((_gen(rng, rng.randint(0, 4)),))
    alpha = "0123456789+-*/%() "
    for _ in range(max(1, n // 3)):
        cases.append(("".join(rng.choice(alpha) for _ in range(rng.randint(0, 8))),))
    for s in ["2+3*4", "-7/2", "7/-2", "-7%2", "7%-2", "-10/3", "10/3", "2*-3",
              "(1+2)*3", "5/0", "5%0", "1+", "", "-5%3", "-5/3"]:
        cases.append((s,))
    return cases
