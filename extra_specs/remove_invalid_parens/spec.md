# Problem: remove invalid parentheses

Implement, in `solution.py`:
```python
def remove_invalid_parentheses(s: str) -> list[str]: ...
```

Remove the **minimum** number of parentheses to make the input string valid (balanced),
and return **all** distinct results. The string contains lowercase letters and the
characters `(` and `)`. A string is valid if parentheses are balanced and properly nested.

Return the results as a list of distinct strings **sorted in ascending (lexicographic)
order** (so the output is deterministic). If the empty string is the only/也 a valid result,
include `""`.

Pinned examples (must hold EXACTLY, note sorted order):
```python
assert remove_invalid_parentheses("()())()") == ["(())()", "()()()"]
assert remove_invalid_parentheses("(a)())()") == ["(a())()", "(a)()()"]
assert remove_invalid_parentheses(")(") == [""]
assert remove_invalid_parentheses("") == [""]
assert remove_invalid_parentheses("abc") == ["abc"]
assert remove_invalid_parentheses("(((") == [""]
assert remove_invalid_parentheses("()") == ["()"]
```
