import random

def _expr(rng, scope, depth):
    if depth <= 0 or rng.random() < 0.4:
        if scope and rng.random() < 0.5:
            return rng.choice(scope)
        return str(rng.randint(-5, 9))
    r = rng.random()
    if r < 0.30:
        op = rng.choice(["+", "-", "*"])
        k = rng.randint(2, 3)
        return "(" + op + " " + " ".join(_expr(rng, scope, depth - 1) for _ in range(k)) + ")"
    if r < 0.45:
        op = rng.choice(["<", ">", "="])
        return f"({op} {_expr(rng, scope, depth-1)} {_expr(rng, scope, depth-1)})"
    if r < 0.62:
        return (f"(if {_expr(rng, scope, depth-1)} "
                f"{_expr(rng, scope, depth-1)} {_expr(rng, scope, depth-1)})")
    if r < 0.80:
        v = "v" + str(rng.randint(0, 9))
        val = _expr(rng, scope, depth - 1)
        body = _expr(rng, scope + [v], depth - 1)
        return f"(let (({v} {val})) {body})"
    # immediately-applied lambda
    p = "p" + str(rng.randint(0, 9))
    body = _expr(rng, scope + [p], depth - 1)
    arg = _expr(rng, scope, depth - 1)
    return f"((lambda ({p}) {body}) {arg})"

_REC_TEMPLATES = [
    # bounded countdown sum
    lambda rng: (f"(define f (lambda (n acc) (if (< n 1) acc (f (- n 1) (+ acc n))))) "
                 f"(f {rng.randint(0,12)} {rng.randint(-3,3)})"),
    # factorial-ish (bounded)
    lambda rng: (f"(define g (lambda (n) (if (< n 1) 1 (* n (g (- n 1)))))) "
                 f"(g {rng.randint(0,8)})"),
    # higher-order: apply twice
    lambda rng: (f"(define twice (lambda (h x) (h (h x)))) "
                 f"(define inc (lambda (k) (+ k {rng.randint(1,4)}))) "
                 f"(twice inc {rng.randint(-4,6)})"),
    # mutual-ish via nested lets and lambdas
    lambda rng: (f"(let ((a {rng.randint(0,6)}) (b {rng.randint(0,6)})) "
                 f"((lambda (x y) (+ (* x x) (* y y))) a b))"),
]

def make_cases(seed, n):
    rng = random.Random(seed)
    cases = []
    for _ in range(n):
        if rng.random() < 0.30:
            cases.append((rng.choice(_REC_TEMPLATES)(rng),))
        else:
            cases.append((_expr(rng, [], rng.randint(1, 5)),))
    for prog in ["(+ 1 2)", "(- 10 3 2)", "(if (< 1 2) 10 20)",
                 "(let ((x 3) (y 4)) (+ x y))", "(let ((x 1)) (let ((x 2)) x))",
                 "((lambda (x) (* x x)) 6)", "(define sq (lambda (n) (* n n))) (sq 9)",
                 "(define fact (lambda (n) (if (< n 1) 1 (* n (fact (- n 1)))))) (fact 5)",
                 "(if (= 0 0) (+ 1 1) 99)", "(* -2 -3 4)"]:
        cases.append((prog,))
    return cases
