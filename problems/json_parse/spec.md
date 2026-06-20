# Problem: JSON parser (match json.loads)

Implement, in `solution.py`:
```python
def parse_json(s: str) -> object: ...
```

Parse a JSON document into Python objects, matching the default semantics of the standard
library `json.loads`:
- objects → `dict`, arrays → `list`.
- strings → `str`, supporting escapes `\" \\ \/ \b \f \n \r \t` and `\uXXXX` (including
  UTF-16 surrogate pairs for characters beyond the BMP).
- numbers → `int` when there is no `.`/`e`/`E`, otherwise `float`. (e.g. `1` → int, `1.0`,
  `1e3` → float.)
- `true`/`false` → `bool`, `null` → `None`.
- Leading and trailing whitespace are allowed.
- On ANY malformed input (trailing commas, leading zeros, unquoted keys, unterminated
  strings/containers, trailing junk, etc.) raise `ValueError`.

Pinned examples (must hold):
```python
assert parse_json('{"a":[1,2.5,true,null],"b":"x\\ny"}') == {"a":[1,2.5,True,None],"b":"x\ny"}
assert parse_json('  [] ') == []
assert parse_json('"\\u0041\\u00e9"') == "Aé"
assert parse_json('-0') == 0
assert parse_json('1e3') == 1000.0
import pytest
```
Malformed examples that must raise `ValueError`: `'{"a":1,}'`, `'[1,]'`, `'01'`, `'{a:1}'`,
`'"abc'`, `'[1 2]'`, `'tru'`, `''`, `'{}garbage'`.
