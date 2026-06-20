import random

def make_cases(seed, n):
    rng = random.Random(seed)
    cases = [(v,) for v in range(-40, 41)]          # exhaustive small range
    for _ in range(n):
        cases.append((rng.randint(-10**9, 10**9),))
    for v in [0, 1, -1, 2, -2, 3, 4, -3, 6, -6, 1000, -1000, 2**31, -(2**31)]:
        cases.append((v,))
    return cases
