# Problem: sum of subarray minimums

Implement, in `solution.py`:
```python
def sum_subarray_mins(arr: list[int]) -> int: ...
```

Return the sum, over every contiguous non-empty subarray, of the minimum element of that
subarray, **modulo 1_000_000_007**.

Constraints: `1 <= len(arr) <= 60000`, `1 <= arr[i] <= 10**9`. Your solution **must run
within a few seconds at the maximum size** — the obvious O(n²) (or O(n³)) approach is too
slow.

Examples:
```python
assert sum_subarray_mins([3, 1, 2, 4]) == 17
assert sum_subarray_mins([11, 81, 94, 43, 3]) == 444
assert sum_subarray_mins([1]) == 1
assert sum_subarray_mins([2, 2, 2]) == 12
```
