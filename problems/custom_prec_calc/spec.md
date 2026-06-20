# Problem: equal-precedence left-to-right calculator (NON-STANDARD)

Implement, in `solution.py`:
```python
def calc(expr: str) -> int: ...
```

**IMPORTANT — this is NOT standard precedence.** All four operators `+ - * /` have the
**same precedence** and are evaluated strictly **left to right**. So `2+3*4` is `(2+3)*4 =
20`, NOT 14. Parentheses `(` `)` override grouping. Operands are non-negative integers;
whitespace is ignored. Division truncates toward zero. Division by zero or malformed input
raises `ValueError`. (There is no unary minus; `-` is only the binary subtraction operator.)

Pinned examples (must hold EXACTLY — mind the non-standard precedence):
```python
assert calc("2+3*4") == 20      # (2+3)*4
assert calc("2*3+4") == 10      # (2*3)+4
assert calc("10-2*3") == 24     # (10-2)*3
assert calc("8/2+2") == 6       # (8/2)+2
assert calc("2+(3*4)") == 14    # parens override
assert calc("100/3") == 33
assert calc("1+2+3+4") == 10
assert calc("(1+2)*(3+4)") == 21
```
Malformed / div-by-zero raise `ValueError`: `"1+"`, `"(1+2"`, `""`, `"1/0"`, `"2**3"`.
