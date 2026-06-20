# Problem: integer expression evaluator

Implement, in a file `solution.py`:

```python
def calc(expr: str) -> int:
    ...
```

`calc` evaluates an integer arithmetic expression and returns an `int`.

Rules:
- Operands are non-negative integers (one or more digits). Whitespace anywhere is ignored.
- Binary operators: `+ - * /` with standard precedence (`*` and `/` bind tighter than `+` and `-`), left-associative.
- Parentheses `(` `)` group sub-expressions.
- Unary minus is allowed before a number or a parenthesis: e.g. `-3`, `2*-3`, `-(3+4)`, `3- -2`. Unary plus is NOT allowed.
- Division is integer division **truncated toward zero**: `7/2 == 3`, `-7/2 == -3`, `7/-2 == -3`, `-7/-2 == 3`.
- On any malformed input (e.g. `"1+"`, `"(1+2"`, `"1++2"`, `""`, `"a"`) raise `ValueError`.
- On division by zero raise `ValueError`.

Public examples (these must pass):
```python
assert calc("3+2*2") == 7
assert calc(" 3/2 ") == 1
assert calc("(1+(4+5+2)-3)+(6+8)") == 23
assert calc("2*-3") == -6
```
