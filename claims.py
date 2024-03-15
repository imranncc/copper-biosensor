"""Check a displayed equation against the exact paired table."""
from fit import fit
from samples import number


def discrepancies(rows, slope, intercept, r2):
    result = fit(rows)
    mismatches = []
    for key, printed in [('slope', slope), ('intercept', intercept), ('r2', r2)]:
        value = number(printed)
        places = len(printed.partition('.')[2])
        exact = getattr(result, key)
        if round(exact, places) != value:
            mismatches.append(key)
    return mismatches
