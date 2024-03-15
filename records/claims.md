# Check displayed coefficients at their printed precision

## Proposed decision

One fixed tolerance ignores significant decimal places. Round exact values to the supplied decimal places with ties to even. A coarse caption can conceal disagreement. Revisit for a different declared rounding convention.

## Discriminating check

For 4/7 the caption 0.57 passes and 0.570 fails. A missing offset is rejected.

## Local test log

`python3 -B -m unittest -v test_claims` passed 3 tests on Python 3.14.2 with synthetic inputs.
