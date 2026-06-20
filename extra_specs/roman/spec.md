# Problem: strict Roman numerals

Implement, in a file `solution.py`:

```python
def to_roman(n: int) -> str: ...
def from_roman(s: str) -> int: ...
```

- `to_roman(n)`: convert integer `n` (must satisfy `1 <= n <= 3999`, else raise `ValueError`) to its **canonical** Roman numeral using subtractive notation (`IV`, `IX`, `XL`, `XC`, `CD`, `CM`). Examples: `4 -> "IV"`, `9 -> "IX"`, `2024 -> "MMXXIV"`, `3999 -> "MMMCMXCIX"`.
- `from_roman(s)`: parse a Roman numeral string to its integer value. Must be **strict**: only accept the *canonical* form. Reject (raise `ValueError`) anything non-canonical or malformed, e.g. `""`, lowercase, unknown letters, `"IIII"`, `"VV"`, `"IL"`, `"IC"`, `"XM"`, `"MMMM"`, `"VX"`. A valid parse must round-trip: `to_roman(from_roman(s)) == s`.

Public examples (these must pass):
```python
assert to_roman(4) == "IV"
assert to_roman(2024) == "MMXXIV"
assert from_roman("MMMCMXCIX") == 3999
assert from_roman("IV") == 4
```
