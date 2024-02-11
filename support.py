"""Check interpolation by removing every repeat at one level together."""
from fit import fit


def holdouts(rows):
    rows = tuple(rows)
    fit(rows)
    levels = sorted({x for x, _ in rows})
    results = []
    for i, level in enumerate(levels):
        item = dict(x=level)
        results.append(item)
        if i == 0 or i == len(levels)-1:
            item.update(status="edge")
            continue
        item.update(span=levels[i+1]-levels[i-1])
        train = [(x, y) for x, y in rows if x != level]
        if len(train) < 3:
            item.update(status="too few rows")
            continue
        if len({y for _, y in train}) == 1:
            item.update(status="flat training response")
            continue
        result = fit(train)
        prediction = result.slope*level + result.intercept
        errors = [y-prediction for x, y in rows if x == level]
        item.update(status="tested", prediction=prediction, errors=errors,
                    max_abs=max(map(abs, errors)))
    return results
