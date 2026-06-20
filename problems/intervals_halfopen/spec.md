# Problem: merge HALF-OPEN intervals (touching does NOT merge)

Implement, in `solution.py`:
```python
def merge(intervals: list[list[int]]) -> list[list[int]]:
    ...
```

Each interval is **half-open** `[start, end)` (includes start, excludes end). Merge intervals
only when they genuinely **overlap** — i.e. they share interior. **IMPORTANT: intervals that
merely touch do NOT merge**: `[1,3)` and `[3,5)` stay separate because point 3 is not inside
`[1,3)`.

- Input may be unsorted, with duplicates and negatives. Return merged intervals sorted by
  start (then by end).
- Every interval must satisfy `start < end` (half-open, non-empty); otherwise raise
  `ValueError`. Do not mutate the input. Empty input → `[]`.

Pinned examples (must hold EXACTLY):
```python
assert merge([[1,3],[3,5]]) == [[1,3],[3,5]]      # touching -> NOT merged
assert merge([[1,4],[2,6]]) == [[1,6]]            # real overlap -> merged
assert merge([[1,2],[2,3],[3,4]]) == [[1,2],[2,3],[3,4]]
assert merge([[1,5],[2,3]]) == [[1,5]]            # contained
assert merge([]) == []
assert merge([[5,8],[1,4],[4,9]]) == [[1,4],[4,9]]  # [1,4) & [4,9) touch -> separate; [4,9) & [5,8) overlap
```
`merge([[5,5]])` and `merge([[5,1]])` raise `ValueError` (start not < end).
