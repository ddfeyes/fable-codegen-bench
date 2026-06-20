def lisp_eval(program):
    toks = _tok(program)
    forms, i = [], 0
    while i < len(toks):
        node, i = _parse(toks, i)
        forms.append(node)
    if not forms:
        raise ValueError("empty program")
    g = {}
    env = [g]
    result = None
    steps = [0]
    for f in forms:
        result = _ev(f, env, steps)
    return result

def _tok(s):
    out, i, n = [], 0, len(s)
    while i < n:
        c = s[i]
        if c.isspace():
            i += 1; continue
        if c in '()':
            out.append(c); i += 1
        else:
            j = i
            while j < n and not s[j].isspace() and s[j] not in '()':
                j += 1
            out.append(s[i:j]); i = j
    return out

def _parse(toks, i):
    if i >= len(toks):
        raise ValueError("unexpected end")
    t = toks[i]
    if t == '(':
        lst = []; i += 1
        while i < len(toks) and toks[i] != ')':
            node, i = _parse(toks, i); lst.append(node)
        if i >= len(toks):
            raise ValueError("unclosed (")
        return lst, i + 1
    if t == ')':
        raise ValueError("unexpected )")
    try:
        return int(t), i + 1
    except ValueError:
        return ('var', t), i + 1

def _lookup(name, env):
    for frame in reversed(env):
        if name in frame:
            return frame[name]
    raise ValueError("unbound: " + name)

def _ev(node, env, steps):
    steps[0] += 1
    if steps[0] > 2_000_000:
        raise ValueError("step limit")
    if isinstance(node, int):
        return node
    if isinstance(node, tuple):       # ('var', name)
        return _lookup(node[1], env)
    if isinstance(node, list):
        if not node:
            raise ValueError("empty combination")
        head = node[0]
        if isinstance(head, tuple):
            op = head[1]
            if op in ('+', '-', '*'):
                if len(node) < 3:
                    raise ValueError("need >=2 args")
                vals = [_ev(a, env, steps) for a in node[1:]]
                r = vals[0]
                for x in vals[1:]:
                    r = r + x if op == '+' else (r - x if op == '-' else r * x)
                return r
            if op in ('<', '>', '='):
                if len(node) != 3:
                    raise ValueError("cmp needs 2 args")
                a = _ev(node[1], env, steps); b = _ev(node[2], env, steps)
                return 1 if (a < b if op == '<' else (a > b if op == '>' else a == b)) else 0
            if op == 'if':
                if len(node) != 4:
                    raise ValueError("if needs 3 parts")
                c = _ev(node[1], env, steps)
                return _ev(node[2] if c != 0 else node[3], env, steps)
            if op == 'let':
                if len(node) != 3:
                    raise ValueError("let form")
                frame = {}
                for b in node[1]:
                    if not (isinstance(b, list) and len(b) == 2 and isinstance(b[0], tuple)):
                        raise ValueError("bad binding")
                    frame[b[0][1]] = _ev(b[1], env, steps)
                return _ev(node[2], env + [frame], steps)
            if op == 'lambda':
                if len(node) != 3:
                    raise ValueError("lambda form")
                params = node[1]
                if not all(isinstance(p, tuple) for p in params):
                    raise ValueError("bad params")
                return ('closure', [p[1] for p in params], node[2], list(env))
            if op == 'define':
                if len(node) != 3 or not isinstance(node[1], tuple):
                    raise ValueError("define form")
                val = _ev(node[2], env, steps)
                env[-1][node[1][1]] = val
                return val
        fn = _ev(head, env, steps)
        args = [_ev(a, env, steps) for a in node[1:]]
        if not (isinstance(fn, tuple) and fn[0] == 'closure'):
            raise ValueError("not a function")
        _, pnames, body, cenv = fn
        if len(pnames) != len(args):
            raise ValueError("arity")
        return _ev(body, cenv + [dict(zip(pnames, args))], steps)
    raise ValueError("bad node")
