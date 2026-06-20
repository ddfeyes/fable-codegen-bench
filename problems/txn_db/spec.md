# Problem: in-memory key-value DB with nested transactions

Implement, in `solution.py`:
```python
def run(commands: list[str]) -> list[str]: ...
```

Process a list of command strings against an in-memory string→string store and return the
list of outputs (only commands that produce output contribute a line, in order).

Commands:
- `SET key value` — set key to value. No output.
- `GET key` — output the current value, or `NULL` if unset.
- `DELETE key` — unset key. No output.
- `COUNT value` — output the number of keys currently set to `value` (as a decimal string).
- `BEGIN` — open a new (possibly nested) transaction. No output.
- `ROLLBACK` — discard the innermost open transaction's changes. If no transaction is open,
  output `NO TRANSACTION`.
- `COMMIT` — permanently apply **all** currently open transactions, closing them. If no
  transaction is open, output `NO TRANSACTION`.

Semantics: writes inside a transaction are visible to `GET`/`COUNT` immediately but are only
made permanent on `COMMIT`; `ROLLBACK` undoes the innermost transaction only (outer ones
remain open). Keys/values are non-empty tokens without spaces. Assume well-formed input.

Pinned examples (must hold EXACTLY):
```python
assert run(["SET a 10", "GET a"]) == ["10"]
assert run(["GET x"]) == ["NULL"]
assert run(["SET a 1", "SET b 1", "COUNT 1", "DELETE a", "COUNT 1"]) == ["2", "1"]
assert run(["BEGIN", "SET a 1", "ROLLBACK", "GET a"]) == ["NULL"]
assert run(["SET a 10", "BEGIN", "SET a 20", "GET a", "ROLLBACK", "GET a"]) == ["20", "10"]
assert run(["BEGIN", "SET a 1", "BEGIN", "SET a 2", "COMMIT", "GET a"]) == ["2"]
assert run(["ROLLBACK"]) == ["NO TRANSACTION"]
assert run(["BEGIN", "SET a 1", "BEGIN", "ROLLBACK", "GET a"]) == ["1"]
assert run(["SET a 1", "BEGIN", "DELETE a", "COUNT 1", "ROLLBACK", "COUNT 1"]) == ["0", "1"]
```
