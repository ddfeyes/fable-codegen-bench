def merge(intervals):
    for iv in intervals:
        if iv[0] >= iv[1]:
            raise ValueError("start must be < end (half-open)")
    arr = sorted([[iv[0], iv[1]] for iv in intervals], key=lambda x: (x[0], x[1]))
    out = []
    for s, e in arr:
        if out and s < out[-1][1]:      # strict overlap; touching (s == end) does NOT merge
            if e > out[-1][1]:
                out[-1][1] = e
        else:
            out.append([s, e])
    return out
