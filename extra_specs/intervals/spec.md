# Problem: merge intervals

Implement, in a file `solution.py`:

```python
def merge(intervals: list[list[int]]) -> list[list[int]]:
    ...
```

Rules:
- Each interval is `[start, end]` with integer bounds, inclusive.
- Merge all intervals that overlap **or merely touch** (share an endpoint): `[1,3]` and `[3,5]` merge into `[1,5]`.
- Intervals with a gap stay separate: `[1,4]` and `[6,8]` → `[[1,4],[6,8]]`.
- Input may be unsorted, contain duplicates, negative numbers, and zero-length intervals `[x,x]`.
- Return the merged intervals as a list of `[start, end]` **sorted ascending by start**.
- Empty input → `[]`.
- If any interval has `start > end`, raise `ValueError`. (Do not mutate the input list.)

Public examples (these must pass):
```python
assert merge([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
assert merge([[1,4],[4,5]]) == [[1,5]]          # touching merges
assert merge([]) == []
assert merge([[1,4],[2,3]]) == [[1,4]]          # contained
```
