import random

def make_cases(seed, n):
    rng = random.Random(seed)
    cases = []
    for _ in range(n):
        num = rng.randint(-200, 200)
        den = rng.randint(-60, 60)
        if den == 0:
            den = 1
        cases.append((num, den))
    # targeted: known repeating / edge denominators
    for num in [0, 1, -1, 7, -7, 22, 100, -100, 1, 4, 50, 13]:
        for den in [1, 2, 3, 6, 7, 8, 9, 11, 333, -3, -7, 990, 12, 14]:
            cases.append((num, den))
    cases.append((0, 5))
    cases.append((0, -5))
    return cases
