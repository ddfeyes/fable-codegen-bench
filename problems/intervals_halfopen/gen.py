import random

def make_cases(seed, n):
    rng = random.Random(seed)
    cases = []
    for _ in range(n):
        k = rng.randint(0, 7)
        data = []
        for _ in range(k):
            a = rng.randint(-8, 8)
            b = rng.randint(-8, 8)
            # ~85% valid (a<b); leave ~15% invalid (a>=b) to exercise validation
            if rng.random() < 0.85:
                if a == b:
                    b += 1
                elif a > b:
                    a, b = b, a
            data.append([a, b])
        cases.append((data,))
    for d in [[[1,3],[3,5]], [[1,4],[2,6]], [[1,2],[2,3],[3,4]], [[1,5],[2,3]], [],
              [[5,8],[1,4],[4,9]], [[0,1],[1,2],[2,3]], [[5,5]], [[5,1]], [[-3,0],[0,2]]]:
        cases.append((d,))
    return cases
