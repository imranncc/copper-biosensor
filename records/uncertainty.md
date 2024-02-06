# Distinguish uncertainty in a mean from a new reading

## Proposed decision

Using one error for both omits fresh noise. Divide residual sum of squares by n−2 to get s². Leverage h is 1/n plus squared distance from mean x divided by centered x sum of squares. Mean variance is s²h and prediction variance is s²(1+h). Slope variance divides s² by centered x sum of squares. Assume independent equal-variance errors about a line. Revisit if repeats are correlated. Reject extrapolation.

## Discriminating check

Squared errors at the center are 8/9 and 32/9. A query 0.001 past either edge fails. A perfect fit flags zero estimated scatter.

## Local test log

`python3 -B -m unittest -v test_uncertainty` passed 3 tests on Python 3.14.2 with synthetic inputs.
