def to_roman(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 1 or n > 3999:
        raise ValueError("out of range")
    vals = [(1000, 'M'), (500, 'D'), (100, 'C'), (50, 'L'), (10, 'X'), (5, 'V'), (1, 'I')]
    out = ''
    for v, sym in vals:
        out += sym * (n // v)
        n %= v
    return out
