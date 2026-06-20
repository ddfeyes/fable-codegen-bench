import random

FUNC = "sum_subarray_mins"
TIME_BUDGET = 4.0
MOD = 10**9 + 7

def reference(arr):
    n = len(arr)
    if n == 0:
        return 0
    left = [0] * n; right = [0] * n; st = []
    for i in range(n):
        while st and arr[st[-1]] > arr[i]:
            st.pop()
        left[i] = i + 1 if not st else i - st[-1]
        st.append(i)
    st = []
    for i in range(n - 1, -1, -1):
        while st and arr[st[-1]] >= arr[i]:
            st.pop()
        right[i] = n - i if not st else st[-1] - i
        st.append(i)
    return sum(arr[i] * left[i] * right[i] for i in range(n)) % MOD

def make_small(seed):
    rng = random.Random(seed)
    cases = [([3, 1, 2, 4],), ([11, 81, 94, 43, 3],), ([1],), ([2, 2, 2],)]
    for _ in range(150):
        k = rng.randint(1, 40)
        cases.append(([rng.randint(1, 50) for _ in range(k)],))
    return cases

def make_big_input(seed):
    rng = random.Random(seed + 2)
    return ([rng.randint(1, 10**9) for _ in range(60000)],)
