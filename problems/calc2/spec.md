# Problem: extended integer expression evaluator

Implement, in `solution.py`:
```python
def calc(expr: str) -> int: ...
```

Evaluate an integer expression. Operands are non-negative integers; whitespace ignored.
Operators and precedence (highest to lowest):
1. `**` exponentiation, **right-associative** (`2**3**2 == 2**(3**2) == 512`). The exponent must be `>= 0`; a negative exponent raises `ValueError`. `0**0 == 1`.
2. unary minus (lower than `**`, so `-2**2 == -(2**2) == -4`).
3. `*`, `/`, `%` (left-associative).
4. `+`, `-` (left-associative).

Parentheses `(` `)` group. Division `/` truncates toward zero. `%` is the remainder
consistent with truncated division: `a % b == a - trunc(a/b)*b` (sign follows the dividend).
Division or modulo by zero raises `ValueError`. Malformed input raises `ValueError`.

Pinned examples (must hold):
```python
assert calc("2+3*4") == 14
assert calc("2**3**2") == 512
assert calc("-2**2") == -4
assert calc("2*-3") == -6
assert calc("7%3") == 1
assert calc("-7%3") == -1
assert calc("7%-3") == 1
assert calc("-10/3") == -3
assert calc("(1+2)**2") == 9
assert calc("2+2**3") == 10
```
`calc("2**-1")`, `calc("5/0")`, `calc("5%0")`, `calc("1+")`, `calc("")` all raise `ValueError`.
