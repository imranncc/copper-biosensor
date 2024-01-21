"""Exact least squares for small, dimensionless teaching examples."""
from fractions import Fraction
from typing import NamedTuple


class Fit(NamedTuple):
    slope: Fraction
    intercept: Fraction
    r2: Fraction
    residuals: tuple


def fit(rows):
    """Use one vote per pair. Only integers and exact fractions are accepted."""
    pairs = tuple(map(tuple, rows))
    n = len(pairs)
    if n < 3:
        raise ValueError("need at least three pairs")
    if any(type(v) not in (int, Fraction) for pair in pairs for v in pair):
        raise TypeError("use integers or fractions")
    x, y = zip(*pairs, strict=True)
    if len(set(x)) == 1 or len(set(y)) == 1:
        raise ValueError("both axes must vary")
    mx, my = Fraction(sum(x), n), Fraction(sum(y), n)
    cross = sum((a - mx) * (b - my) for a, b in pairs)
    slope = cross / sum((a - mx) ** 2 for a in x)
    intercept = my - slope * mx
    residuals = tuple(b - (slope * a + intercept) for a, b in pairs)
    total = sum((b - my) ** 2 for b in y)
    return Fit(slope, intercept, 1 - sum(r*r for r in residuals) / total, residuals)
