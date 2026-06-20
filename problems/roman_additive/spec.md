# Problem: ADDITIVE-ONLY Roman numerals (NO subtractive notation)

Implement, in `solution.py`:
```python
def to_roman(n: int) -> str: ...
```

Convert integer `n` (`1 <= n <= 3999`, else `ValueError`) to Roman numerals using **purely
additive notation** — subtractive forms like `IV`, `IX`, `XL`, `CM` are **NOT used**. So
`4` is `IIII`, `9` is `VIIII`, `40` is `XXXX`, `90` is `LXXXX`, `400` is `CCCC`, `900` is
`DCCCC`. The symbols, from largest, are `M`(1000) `D`(500) `C`(100) `L`(50) `X`(10) `V`(5)
`I`(1), greedily emitted in descending order.

Pinned examples (must hold EXACTLY):
```python
assert to_roman(1) == "I"
assert to_roman(4) == "IIII"
assert to_roman(9) == "VIIII"
assert to_roman(40) == "XXXX"
assert to_roman(90) == "LXXXX"
assert to_roman(2024) == "MMXXIIII"
assert to_roman(1994) == "MDCCCCLXXXXIIII"
assert to_roman(3999) == "MMMDCCCCLXXXXVIIII"
```
