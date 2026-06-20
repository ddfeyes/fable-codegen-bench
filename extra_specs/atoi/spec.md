# Problem: string to 32-bit signed integer (myAtoi)

Implement, in `solution.py`:
```python
def my_atoi(s: str) -> int: ...
```

Apply these steps in order:
1. Skip leading ASCII space characters `' '` only (other whitespace like tab/newline are NOT skipped; they act as stop characters).
2. Optionally read a single `'+'` or `'-'` sign (default positive).
3. Read consecutive digits `0`–`9` until the first non-digit. Stop there; ignore the rest.
4. If no digits were read, the value is `0`.
5. Clamp the result to the 32-bit signed range: if it exceeds `2147483647` return `2147483647`; if below `-2147483648` return `-2147483648`.

Return the integer.

Pinned examples (must hold):
```python
assert my_atoi("42") == 42
assert my_atoi("   -042") == -42
assert my_atoi("1337c0d3") == 1337
assert my_atoi("0-1") == 0
assert my_atoi("words and 987") == 0
assert my_atoi("-91283472332") == -2147483648
assert my_atoi("+1") == 1
assert my_atoi("+-12") == 0
assert my_atoi("  +0 123") == 0
assert my_atoi("") == 0
assert my_atoi("   ") == 0
assert my_atoi("2147483648") == 2147483647
```
