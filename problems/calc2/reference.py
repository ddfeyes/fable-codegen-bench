def calc(expr):
    toks, i, n = [], 0, len(expr)
    while i < n:
        c = expr[i]
        if c.isspace():
            i += 1; continue
        if c.isdigit():
            j = i
            while j < n and expr[j].isdigit():
                j += 1
            toks.append(('num', int(expr[i:j]))); i = j
        elif c == '*' and i + 1 < n and expr[i + 1] == '*':
            toks.append(('**', '**')); i += 2
        elif c in '+-*/%()':
            toks.append((c, c)); i += 1
        else:
            raise ValueError("bad char")
    pos = 0
    def peek(): return toks[pos][0] if pos < len(toks) else None
    def adv():
        nonlocal pos
        t = toks[pos]; pos += 1; return t
    def expr_():
        v = term_()
        while peek() in ('+', '-'):
            op = adv()[0]; r = term_(); v = v + r if op == '+' else v - r
        return v
    def term_():
        v = unary_()
        while peek() in ('*', '/', '%'):
            op = adv()[0]; r = unary_()
            if op == '*':
                v = v * r
            else:
                if r == 0:
                    raise ValueError("div/mod by zero")
                q = abs(v) // abs(r)
                if (v < 0) != (r < 0):
                    q = -q
                v = (q if op == '/' else v - q * r)
        return v
    def unary_():
        if peek() == '-':
            adv(); return -unary_()
        return power_()
    def power_():
        b = atom_()
        if peek() == '**':
            adv(); e = unary_()
            if e < 0:
                raise ValueError("negative exponent")
            b = b ** e
        return b
    def atom_():
        t = peek()
        if t == '(':
            adv(); v = expr_()
            if peek() != ')':
                raise ValueError("missing )")
            adv(); return v
        if t == 'num':
            return adv()[1]
        raise ValueError("unexpected")
    if not toks:
        raise ValueError("empty")
    v = expr_()
    if pos != len(toks):
        raise ValueError("trailing")
    return v
