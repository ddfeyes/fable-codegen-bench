import random

FUNC = "count_inversions"
TIME_BUDGET = 4.0

def reference(arr):
    def sort(a):
        if len(a) <= 1:
            return a, 0
        m = len(a) // 2
        L, cl = sort(a[:m]); R, cr = sort(a[m:])
        merged = []; i = j = 0; inv = cl + cr
        while i < len(L) and j < len(R):
            if L[i] <= R[j]:
                merged.append(L[i]); i += 1
            else:
                merged.append(R[j]); j += 1; inv += len(L) - i
        merged.extend(L[i:]); merged.extend(R[j:])
        return merged, inv
    return sort(list(arr))[1]

def make_small(seed):
    rng = random.Random(seed)
    cases = [([],), ([1],), ([3, 2, 1],), ([2, 4, 1, 3, 5],), ([1, 1, 1],)]
    for _ in range(150):
        k = rng.randint(0, 40)
        cases.append(([rng.randint(-20, 20) for _ in range(k)],))
    return cases

def make_big_input(seed):
    rng = random.Random(seed + 1)
    return ([rng.randint(0, 10**9) for _ in range(200000)],)
