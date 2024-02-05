# Separate repeat scatter from departures of level means

## Proposed decision

Averaging away repeats hides scatter. Weight each squared mean departure by its level count so the two sums add to total squared error. Their degrees of freedom are n minus the level count and the level count minus two. Zero degrees of freedom means unavailable. Revisit weighting for unequal variances.

## Discriminating check

Unbalanced rows give within-level sum 10. A curved example has R² above 0.999 yet departure sum 28.

## Local test log

`python3 -B -m unittest -v test_repeats` passed 4 tests on Python 3.14.2 with synthetic inputs.
