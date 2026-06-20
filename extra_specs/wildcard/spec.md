# Problem: wildcard pattern matching

Implement, in a file `solution.py`:

```python
def is_match(s: str, p: str) -> bool:
    ...
```

Return `True` iff pattern `p` matches the ENTIRE string `s` (not a partial match). The pattern may contain:
- `?` — matches any single character.
- `*` — matches any sequence of characters, **including the empty sequence**.
- any other character matches itself literally.

`s` contains only lowercase English letters. `p` contains lowercase letters, `?`, and `*`. Either may be empty.

Public examples (these must pass):
```python
assert is_match("aa", "a") is False
assert is_match("aa", "*") is True
assert is_match("cb", "?a") is False
assert is_match("adceb", "*a*b") is True
assert is_match("acdcb", "a*c?b") is False
```
