# Problem: count inversions

Implement, in `solution.py`:
```python
def count_inversions(arr: list[int]) -> int: ...
```

Return the number of pairs `(i, j)` with `i < j` and `arr[i] > arr[j]`.

Constraints: `0 <= len(arr) <= 200000`, values are arbitrary integers. Your solution
**must run within a few seconds at the maximum size** — a quadratic O(n²) scan will be too
slow. Empty or single-element arrays return `0`.

Examples:
```python
assert count_inversions([]) == 0
assert count_inversions([1, 2, 3]) == 0
assert count_inversions([3, 2, 1]) == 3
assert count_inversions([2, 4, 1, 3, 5]) == 3
assert count_inversions([1, 1, 1]) == 0
```
