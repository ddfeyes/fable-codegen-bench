def run(commands):
    base = {}
    stack = []   # list of layers; layer[k] = value, or None to mark deletion
    out = []

    def get(k):
        for layer in reversed(stack):
            if k in layer:
                return layer[k]      # None => deleted in this layer
        return base.get(k)

    def effective():
        d = dict(base)
        for layer in stack:
            for k, v in layer.items():
                if v is None:
                    d.pop(k, None)
                else:
                    d[k] = v
        return d

    for cmd in commands:
        p = cmd.split()
        op = p[0]
        if op == "SET":
            (stack[-1] if stack else base)[p[1]] = p[2]
        elif op == "DELETE":
            if stack:
                stack[-1][p[1]] = None
            else:
                base.pop(p[1], None)
        elif op == "GET":
            v = get(p[1])
            out.append(v if v is not None else "NULL")
        elif op == "COUNT":
            d = effective()
            out.append(str(sum(1 for vv in d.values() if vv == p[1])))
        elif op == "BEGIN":
            stack.append({})
        elif op == "ROLLBACK":
            if not stack:
                out.append("NO TRANSACTION")
            else:
                stack.pop()
        elif op == "COMMIT":
            if not stack:
                out.append("NO TRANSACTION")
            else:
                d = effective()
                base.clear(); base.update(d); stack.clear()
        else:
            raise ValueError("bad command: " + cmd)
    return out
