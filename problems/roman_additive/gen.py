import random

def make_cases(seed, n):
    rng = random.Random(seed)
    cases = [(v,) for v in range(1, 60)]            # all small (subtractive-tempting) values
    for _ in range(n):
        cases.append((rng.randint(1, 3999),))
    for v in [0, -1, 4000, 5000, 1, 4, 9, 40, 90, 400, 900, 2024, 1994, 3999, 3888, 444]:
        cases.append((v,))
    return cases
