"""Canonical SVG, with one indexed observation and residual per input row."""
from fractions import Fraction as F
from fit import fit


def fmt(value):
    return f"{float(value):.3f}"


def scale(values, start, end):
    low, high = min(values), max(values)
    return lambda v: start + F(v-low, high-low)*(end-start)


def draw(rows):
    rows = tuple(rows)
    model = fit(rows)
    xs, ys = zip(*rows)
    fitted = [y-r for y, r in zip(ys, model.residuals)]
    peak = max(map(abs, model.residuals))
    sx = scale(xs, 100, 720)
    sy = scale(ys + tuple(fitted), 262, 90)
    sr = scale((-peak, peak), 458, 338) if peak else lambda _: 398
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 540" role="img" aria-labelledby="t d">',
             '<title id="t">Synthetic observations and signed residuals</title>',
             '<desc id="d">The upper panel compares readings to the fitted line. The lower panel shows observed minus fitted.</desc>',
             '<rect width="820" height="540" fill="#faf9f5"/>',
             '<g fill="#123449" font-family="sans-serif" font-size="15">',
             '<text x="40" y="42" font-size="23">Synthetic calibration</text>',
             f'<text x="720" y="42" text-anchor="end">n = {len(rows)}   ·   R² = {float(model.r2):.5f}</text>',
             '<text x="40" y="70">Response</text>',
             '<text x="40" y="313">Residual</text>',
             '<text x="410" y="520" text-anchor="middle">Input level (dimensionless)</text>']
    for y, value in [(90, max(ys + tuple(fitted))), (262, min(ys + tuple(fitted))),
                     (398, 0)] + ([(338, peak), (458, -peak)] if peak else []):
        parts.append(f'<path stroke="#ccd4d4" d="M100 {y}H720"/>')
        parts.append(f'<text x="92" y="{y+5}" text-anchor="end" font-size="12">{float(value):.5g}</text>')
    for x in (min(xs), max(xs)):
        parts.append(f'<text x="{fmt(sx(x))}" y="488" text-anchor="middle">{float(x):.12g}</text>')
    a, b = [fmt(sy(model.slope*x + model.intercept)) for x in (min(xs), max(xs))]
    parts.append(f'<path stroke="#16786b" stroke-width="3" d="M100 {a}L720 {b}"/>')
    for i, ((x, y), r) in enumerate(zip(rows, model.residuals), 1):
        for role, pixel, color in [('reading', sy(y), '#143e62'), ('error', sr(r), '#b34425')]:
            parts.append(f'<circle id="{role}-{i}" cx="{fmt(sx(x))}" cy="{fmt(pixel)}" r="5" '
                         f'fill="{color}"><title>Row {i} | x {x} | y {y} | residual {r}</title></circle>')
    return '\n'.join(parts + ['</g></svg>']) + '\n'


def verify(rows, candidate):
    """Compare untrusted bytes as data only. Never parse or execute a supplied SVG."""
    if candidate != draw(rows).encode('utf-8'):
        raise ValueError("figure differs from the canonical rendering")
