# Fit an offset and keep each signed residual

## Proposed decision

A zero constraint shifts the baseline. Use centered sums and a free intercept. Exact arithmetic costs more on large tables. Revisit only for an independently fixed baseline.

## Discriminating check

Repeated zero inputs yield intercept 2 and R² 4/7. Translating x by 10²⁰ preserves the slope.

## Local test log

`python3 -B -m unittest -v test_fit` passed 4 tests on Python 3.14.2 with synthetic inputs.
