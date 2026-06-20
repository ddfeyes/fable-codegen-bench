# Problem: expression add operators

Implement, in `solution.py`:
```python
def add_operators(num: str, target: int) -> list[str]: ...
```

`num` is a string of digits. Insert the binary operators `+`, `-`, `*` (or nothing) between
the digits so that the resulting expression evaluates to `target`. Return **all** such
expressions, **sorted in ascending (lexicographic) order**.

Rules:
- Operands are formed by concatenating consecutive digits, but **may not have a leading
  zero** unless the operand is exactly `"0"` (so `"05"` is invalid, `"0"` is fine).
- Evaluation follows normal precedence: `*` binds tighter than `+`/`-`.
- `target` can be any integer (including negative). Standard mathematical integer evaluation.

Pinned examples (must hold EXACTLY, sorted):
```python
assert add_operators("123", 6) == ["1*2*3", "1+2+3"]
assert add_operators("232", 8) == ["2*3+2", "2+3*2"]
assert add_operators("105", 5) == ["1*0+5", "10-5"]
assert add_operators("00", 0) == ["0*0", "0+0", "0-0"]
assert add_operators("3456237490", 9191) == []
assert add_operators("1", 1) == ["1"]
assert add_operators("1", 2) == []
```
