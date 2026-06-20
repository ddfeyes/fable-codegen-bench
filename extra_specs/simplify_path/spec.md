# Problem: simplify Unix path

Implement, in `solution.py`:
```python
def simplify_path(path: str) -> str: ...
```

Given an absolute Unix-style path, return its canonical form:
- The path always starts with `/`. The result always starts with `/`.
- Collapse multiple consecutive slashes into one.
- `.` refers to the current directory — remove it.
- `..` moves up one directory — pop the last real directory if any; at root it has no effect.
- Any other segment is a directory/file name; keep it verbatim (segments may contain dots like `...` or `a.b` — only exactly `.` and `..` are special).
- The canonical path has no trailing slash, except the root which is exactly `"/"`.

Pinned examples (must hold):
```python
assert simplify_path("/home/") == "/home"
assert simplify_path("/../") == "/"
assert simplify_path("/home//foo/") == "/home/foo"
assert simplify_path("/a/./b/../../c/") == "/c"
assert simplify_path("/...") == "/..."
assert simplify_path("/a/../../b/../c//.//") == "/c"
assert simplify_path("/") == "/"
assert simplify_path("/a/..") == "/"
assert simplify_path("/.hidden/..foo/") == "/.hidden/..foo"
```
