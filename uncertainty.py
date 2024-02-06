"""Classical unweighted line model, with exact variance calculations."""
from fractions import Fraction
from math import sqrt
from fit import fit


def estimate(rows, at):
    rows = tuple(rows)
    result = fit(rows)
    if type(at) not in (int, Fraction):
        raise TypeError("query must be an integer or fraction")
    xs = [x for x, _ in rows]
    if not min(xs) <= at <= max(xs):
        raise ValueError("query outside observed range")
    n = len(rows)
    center = Fraction(sum(xs), n)
    spread = sum((x-center)**2 for x in xs)
    mse = sum(r*r for r in result.residuals) / (n-2)
    leverage = Fraction(1, n) + (at-center)**2 / spread
    return dict(at=at, fitted=result.slope*at + result.intercept,
                residual_df=n-2, mse=mse, leverage=leverage,
                slope_se=sqrt(mse/spread), mean_se=sqrt(mse*leverage),
                prediction_se=sqrt(mse*(1+leverage)),
                zero_residual_variance=(mse == 0))
