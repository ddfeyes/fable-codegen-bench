import random

def _atom(rng):
    return str(rng.randint(0, 9))

def _pow(rng):
    # bounded ** so values never explode: tiny digit operands, chain len <=2
    base = str(rng.randint(0, 3))
    if rng.random() < 0.4:
        return base + "**" + str(rng.randint(0, 3))
    return base + "**" + str(rng.randint(0, 3)) + "**" + str(rng.randint(0, 3))

def _gen(rng, depth):
    if depth <= 0 or rng.random() < 0.35:
        r = rng.random()
        if r < 0.25:
            return _pow(rng)
        if r < 0.4:
            return "-" + _atom(rng)
        return _atom(rng)
    r = rng.random()
    if r < 0.15:
        return "(" + _gen(rng, depth - 1) + ")"
    if r < 0.28:
        return "-" + _gen(rng, depth - 1)
    op = rng.choice(["+", "-", "*", "/", "%"])
    return _gen(rng, depth - 1) + op + _gen(rng, depth - 1)

def make_cases(seed, n):
    rng = random.Random(seed)
    cases = []
    for _ in range(n):
        cases.append((_gen(rng, rng.randint(0, 4)),))
    # malformed strings
    alpha = "0123456789+-*/%() "
    for _ in range(max(1, n // 3)):
        L = rng.randint(0, 8)
        cases.append(("".join(rng.choice(alpha) for _ in range(L)),))
    for s in ["2+3*4", "2**3**2", "-2**2", "2*-3", "7%3", "-7%3", "7%-3",
              "-10/3", "(1+2)**2", "2+2**3", "2**-1", "5/0", "5%0", "1+", "", "3**0", "0**0"]:
        cases.append((s,))
    return cases
