# Problem: scramble string

Implement, in `solution.py`:
```python
def is_scramble(s1: str, s2: str) -> bool: ...
```

`s2` is a scramble of `s1` if `s1 == s2`, OR there is a split index `i` with `1 <= i < len`
such that EITHER:
- `is_scramble(s1[:i], s2[:i])` AND `is_scramble(s1[i:], s2[i:])`  (no swap), OR
- `is_scramble(s1[:i], s2[len-i:])` AND `is_scramble(s1[i:], s2[:len-i])`  (swap the two parts).

`s1` and `s2` consist of lowercase letters. If `len(s1) != len(s2)`, return `False`.
(Equal-length strings with different character multisets are not scrambles → `False`.)

Pinned examples (must hold):
```python
assert is_scramble("great", "rgeat") is True
assert is_scramble("abcde", "caebd") is False
assert is_scramble("a", "a") is True
assert is_scramble("ab", "ba") is True
assert is_scramble("abc", "abc") is True
assert is_scramble("abcd", "abcd") is True
```
