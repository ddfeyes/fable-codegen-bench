# Problem: calculator with FLOORED division (NON-STANDARD rounding)

Implement, in `solution.py`:
```python
def calc(expr: str) -> int: ...
```

Standard precedence (`*`, `/`, `%` bind tighter than `+`, `-`; left-associative), parentheses,
and unary minus. Operands are non-negative integers; whitespace ignored.

**IMPORTANT — division rounds toward NEGATIVE INFINITY (floor), not toward zero**, and `%`
is the matching floored remainder (its sign follows the DIVISOR). I.e. they behave exactly
like Python's `//` and `%`. So `-7/2 == -4` (not -3) and `-7%2 == 1` (not -1). Division or
modulo by zero, or malformed input, raises `ValueError`.

Pinned examples (must hold EXACTLY):
```python
assert calc("2+3*4") == 14
assert calc("-7/2") == -4
assert calc("7/-2") == -4
assert calc("-7%2") == 1
assert calc("7%-2") == -1
assert calc("-10/3") == -4
assert calc("10/3") == 3
assert calc("2*-3") == -6
assert calc("(1+2)*3") == 9
```
`"5/0"`, `"5%0"`, `"1+"`, `""` raise `ValueError`.
