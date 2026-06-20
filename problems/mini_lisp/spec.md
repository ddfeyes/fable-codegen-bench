# Problem: a mini-Lisp interpreter

Implement, in `solution.py`:
```python
def lisp_eval(program: str) -> int: ...
```

Evaluate a program written in a small Lisp dialect and return the integer value of the LAST
top-level form. The language (all values are integers):

- **Integer literals**: e.g. `42`, `-3`.
- **Variables**: symbols, resolved by **lexical scope**.
- **Arithmetic**: `(+ a b ...)`, `(- a b ...)`, `(* a b ...)` — variadic with **at least two**
  arguments, left-associative (`(- 10 3 2)` = 5).
- **Comparisons**: `(< a b)`, `(> a b)`, `(= a b)` — exactly two args, return `1` (true) or `0`.
- **Conditional**: `(if cond then else)` — `cond` is true iff it evaluates to a **non-zero**
  integer.
- **Local binding**: `(let ((v1 e1) (v2 e2) ...) body)` — bindings evaluated in the enclosing
  scope, then `body` in the extended scope. Inner bindings shadow outer ones.
- **Functions**: `(lambda (p1 p2 ...) body)` evaluates to a closure capturing the current
  scope (lexical). Application `(f a1 a2 ...)` calls a closure; argument count must match.
- **Definition**: `(define name expr)` binds `name` at the top level (enables recursion).
- A program is a whitespace-separated sequence of forms; the result is the value of the last.

Any error (unbound variable, wrong arity, applying a non-function, malformed syntax, empty
program) raises `ValueError`.

Pinned examples (must hold EXACTLY):
```python
assert lisp_eval("(+ 1 2)") == 3
assert lisp_eval("(- 10 3 2)") == 5
assert lisp_eval("(if (< 1 2) 10 20)") == 10
assert lisp_eval("(let ((x 3) (y 4)) (+ x y))") == 7
assert lisp_eval("(let ((x 1)) (let ((x 2)) x))") == 2
assert lisp_eval("((lambda (x) (* x x)) 6)") == 36
assert lisp_eval("(define sq (lambda (n) (* n n))) (sq 9)") == 81
assert lisp_eval("(define fact (lambda (n) (if (< n 1) 1 (* n (fact (- n 1)))))) (fact 5)") == 120
```
