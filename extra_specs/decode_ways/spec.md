# Problem: decode ways

Implement, in `solution.py`:
```python
def num_decodings(s: str) -> int: ...
```

A message of digits is decoded by mapping `1->A`, `2->B`, ..., `26->Z`. Given a digit string
`s`, return the number of ways to decode it. A single digit maps if it is `1`–`9` (a `0`
alone cannot be decoded). A pair of digits maps if it forms a number `10`–`26`. Leading
zeros make a segment undecodable (e.g. `"06"` cannot be decoded as `6`).

`s` consists of digits only (possibly empty). The empty string has exactly one decoding (`1`).
If `s` cannot be decoded at all, return `0`.

Pinned examples (must hold):
```python
assert num_decodings("") == 1
assert num_decodings("0") == 0
assert num_decodings("06") == 0
assert num_decodings("12") == 2
assert num_decodings("226") == 3
assert num_decodings("10") == 1
assert num_decodings("100") == 0
assert num_decodings("101") == 1
assert num_decodings("11106") == 2
assert num_decodings("27") == 1
```
