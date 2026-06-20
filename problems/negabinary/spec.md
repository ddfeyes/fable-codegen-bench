# Problem: base −2 (negabinary) representation

Implement, in `solution.py`:
```python
def to_negabinary(n: int) -> str: ...
```

Return the representation of integer `n` in **base −2** (negabinary), as a string of `'0'`
and `'1'` digits with no leading zeros (except the value `0`, which is `"0"`). Negabinary can
represent every integer — positive, negative, and zero — without a sign. The digit at
position `k` (from the right, 0-indexed) has place value `(-2)**k`.

For example `"110"` = `1·(-2)² + 1·(-2)¹ + 0·(-2)⁰ = 4 − 2 + 0 = 2`.

Pinned examples (must hold EXACTLY):
```python
assert to_negabinary(0) == "0"
assert to_negabinary(1) == "1"
assert to_negabinary(2) == "110"
assert to_negabinary(3) == "111"
assert to_negabinary(4) == "100"
assert to_negabinary(-1) == "11"
assert to_negabinary(-2) == "10"
assert to_negabinary(-3) == "1101"
assert to_negabinary(6) == "11010"
assert to_negabinary(-6) == "1110"
```
