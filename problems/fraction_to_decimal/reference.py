def fraction_to_decimal(numerator, denominator):
    if denominator == 0:
        raise ValueError("zero denominator")
    if numerator == 0:
        return "0"
    sign = "-" if (numerator < 0) ^ (denominator < 0) else ""
    num, den = abs(numerator), abs(denominator)
    intpart, rem = divmod(num, den)
    if rem == 0:
        return sign + str(intpart)
    res = sign + str(intpart) + "."
    seen, frac = {}, ""
    while rem != 0 and rem not in seen:
        seen[rem] = len(frac)
        rem *= 10
        frac += str(rem // den)
        rem %= den
    if rem == 0:
        return res + frac
    idx = seen[rem]
    return res + frac[:idx] + "(" + frac[idx:] + ")"
