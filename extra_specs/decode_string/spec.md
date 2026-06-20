# Problem: decode string

Implement, in `solution.py`:
```python
def decode_string(s: str) -> str: ...
```

Decode an encoded string. The encoding rule is `k[encoded_string]`, where the
`encoded_string` inside the square brackets is repeated exactly `k` times. `k` is a
positive integer (one or more digits, may be multi-digit like `12[a]`). Brackets may be
nested. Outside/between brackets are plain lowercase letters. The input is always valid:
well-formed, only lowercase letters, digits, and `[` `]`; digits appear only as repeat
counts immediately before a `[`.

Pinned examples (must hold):
```python
assert decode_string("3[a]2[bc]") == "aaabcbc"
assert decode_string("3[a2[c]]") == "accaccacc"
assert decode_string("2[abc]3[cd]ef") == "abcabccdcdcdef"
assert decode_string("abc") == "abc"
assert decode_string("10[a]") == "aaaaaaaaaa"
assert decode_string("2[2[2[z]]]") == "zzzzzzzz"
assert decode_string("") == ""
```
