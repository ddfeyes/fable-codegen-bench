# Problem: LRU cache with TTL (deterministic clock)

Implement, in a file `solution.py`:

```python
class LRUCacheTTL:
    def __init__(self, capacity: int): ...
    def put(self, key, value, now: int, ttl: int) -> None: ...
    def get(self, key, now: int): ...
```

Time is an integer passed in explicitly (no real clock). Rules:

- `__init__`: `capacity` must be an `int >= 1`, else raise `ValueError`.
- An entry put at time `now` with `ttl` **expires at `now + ttl`**; it is considered expired when the current time `t` satisfies `t >= now + ttl`. `ttl` must be `> 0`, else raise `ValueError`.
- `put(key, value, now, ttl)`:
  - If `key` already exists: update its value and expiry, and mark it most-recently-used.
  - If `key` is new:
    1. First purge every entry already expired at `now` (i.e. `expiry <= now`).
    2. If the cache is still at `capacity`, evict the **least-recently-used** entry.
    3. Insert the new key as most-recently-used.
- `get(key, now)`:
  - If `key` is absent → return `None`.
  - If `key` is present but expired (`now >= expiry`) → remove it and return `None`.
  - Otherwise → mark it most-recently-used and return its value.
- "Use" (for recency) = a successful `get` hit OR any `put` (insert or update).

Public examples (these must pass):
```python
c = LRUCacheTTL(2)
c.put("a", 1, now=0, ttl=10)
c.put("b", 2, now=0, ttl=10)
assert c.get("a", now=1) == 1          # a now most-recently-used
c.put("c", 3, now=2, ttl=10)           # capacity full -> evict LRU = b
assert c.get("b", now=3) is None
assert c.get("a", now=3) == 1
assert c.get("a", now=10) is None      # expired at 0+10
```
