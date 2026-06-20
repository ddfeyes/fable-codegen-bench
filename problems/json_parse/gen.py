import random, json

def _val(rng, depth):
    r = rng.random()
    if depth <= 0 or r < 0.35:
        c = rng.random()
        if c < 0.25: return rng.randint(-1000, 1000)
        if c < 0.45: return round(rng.uniform(-1000, 1000), rng.randint(1, 4))
        if c < 0.55: return rng.choice([True, False, None])
        if c < 0.70: return rng.choice([1e3, 1.5e-3, -0.0, 12.0])
        # strings with tricky content
        pool = ["a", "b", "", "x\ny", 'q"q', "back\\slash", "tab\tend",
                "é", "ünïçödé", "emoji😀face", "/slash", "\r\f\b"]
        return rng.choice(pool)
    if r < 0.68:
        return [_val(rng, depth - 1) for _ in range(rng.randint(0, 4))]
    return {("k%d" % rng.randint(0, 5)): _val(rng, depth - 1) for _ in range(rng.randint(0, 4))}

def make_cases(seed, n):
    rng = random.Random(seed)
    cases = []
    for _ in range(n):
        v = _val(rng, rng.randint(0, 4))
        ensure = rng.random() < 0.5
        s = json.dumps(v, ensure_ascii=ensure)
        # random whitespace padding
        if rng.random() < 0.3:
            s = "  " + s + "  "
        cases.append((s,))
        # ~40%: mutate to (usually) malformed
        if rng.random() < 0.4 and s.strip():
            m = list(s)
            op = rng.random()
            if op < 0.3:
                del m[rng.randrange(len(m))]
            elif op < 0.5:
                m.insert(rng.randrange(len(m) + 1), rng.choice(",]}\""))
            elif op < 0.7:
                m = list(s[:rng.randrange(1, len(s) + 1)])  # truncate
            else:
                m.append(rng.choice("}],x0"))
            cases.append(("".join(m),))
    # targeted edges
    for s in ['{"a":1,}', '[1,]', '01', '{a:1}', '"abc', '[1 2]', 'tru', '', '{}x',
              '-0', '1e3', '1.0', '"\\u0041\\u00e9"', '[]', '{}', 'null', 'true',
              '"\\ud83d\\ude00"', '  12  ', '1.', '.5', '+1', '00', '[1,2,3]',
              '{"x": {"y": [true, false, null]}}', '1e', 'NaN']:
        cases.append((s,))
    return cases
