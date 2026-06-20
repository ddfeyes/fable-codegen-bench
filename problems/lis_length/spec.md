# Problem: longest strictly increasing subsequence length

Implement, in `solution.py`:
```python
def lis_length(arr: list[int]) -> int: ...
```

Return the length of the longest **strictly increasing** subsequence of `arr` (elements
need not be contiguous).

Constraints: `0 <= len(arr) <= 200000`, values are arbitrary integers. Your solution
**must run within a few seconds at the maximum size** — the classic O(n²) DP is too slow.
Empty array returns `0`.

Examples:
```python
assert lis_length([]) == 0
assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4
assert lis_length([0, 1, 0, 3, 2, 3]) == 4
assert lis_length([7, 7, 7, 7]) == 1
assert lis_length([1, 3, 2, 4]) == 3
```
