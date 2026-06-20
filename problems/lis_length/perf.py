import random, bisect

FUNC = "lis_length"
TIME_BUDGET = 4.0

def reference(arr):
    tails = []
    for x in arr:
        i = bisect.bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)

def make_small(seed):
    rng = random.Random(seed)
    cases = [([],), ([10, 9, 2, 5, 3, 7, 101, 18],), ([0, 1, 0, 3, 2, 3],),
             ([7, 7, 7, 7],), ([1, 3, 2, 4],)]
    for _ in range(150):
        k = rng.randint(0, 40)
        cases.append(([rng.randint(-20, 20) for _ in range(k)],))
    return cases

def make_big_input(seed):
    rng = random.Random(seed + 3)
    return ([rng.randint(0, 10**9) for _ in range(200000)],)
