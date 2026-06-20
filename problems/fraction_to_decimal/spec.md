# Problem: fraction to recurring decimal

Implement, in `solution.py`:
```python
def fraction_to_decimal(numerator: int, denominator: int) -> str: ...
```

Return the string form of `numerator/denominator`.
- If `denominator == 0`, raise `ValueError`.
- If it divides evenly, return the integer/finite-decimal form (no trailing zeros, no trailing dot): `1/2 -> "0.5"`, `2/1 -> "2"`, `0/5 -> "0"`.
- If the fractional part repeats, enclose the repeating block in parentheses: `2/3 -> "0.(6)"`, `4/333 -> "0.(012)"`, `1/6 -> "0.1(6)"`.
- Sign: negative iff exactly one of numerator/denominator is negative. `-50/8 -> "-6.25"`, `1/-3 -> "-0.(3)"`. Zero is never `"-0"`.
- No leading `+`. Integer part has no leading zeros (except a lone `0`).

Pinned examples (must hold):
```python
assert fraction_to_decimal(1, 2) == "0.5"
assert fraction_to_decimal(2, 1) == "2"
assert fraction_to_decimal(2, 3) == "0.(6)"
assert fraction_to_decimal(4, 333) == "0.(012)"
assert fraction_to_decimal(1, 6) == "0.1(6)"
assert fraction_to_decimal(-50, 8) == "-6.25"
assert fraction_to_decimal(0, 5) == "0"
assert fraction_to_decimal(1, -3) == "-0.(3)"
assert fraction_to_decimal(7, 7) == "1"
```
