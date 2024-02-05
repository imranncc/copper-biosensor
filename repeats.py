"""Separate within-level scatter from departure of level means from a line."""
from collections import defaultdict
from fractions import Fraction
from fit import fit


def partition(rows):
    rows = tuple(rows)
    result = fit(rows)
    groups = defaultdict(list)
    for x, y in rows:
        groups[x].append(y)
    levels = []
    pure = lack = 0
    for x, ys in sorted(groups.items()):
        count = len(ys)
        mean = Fraction(sum(ys), count)
        within = sum((y - mean)**2 for y in ys)
        pure += within
        lack += count * (mean - result.slope*x - result.intercept)**2
        levels.append(dict(x=x, count=count, mean=mean, within_ss=within))
    return dict(levels=levels, pure_ss=pure, pure_df=len(rows)-len(groups),
                lack_ss=lack, lack_df=len(groups)-2)
