# Hold out entire input levels when checking interpolation

## Proposed decision

Row-wise splits leak repeats. Remove the whole level and report the distance between adjacent training levels. Endpoints would require extrapolation. Leave them unscored along with undersized or flat training sets. Revisit for independent validation tables.

## Discriminating check

Adding an extreme repeat leaves the held-out prediction at 2 across a gap of 7 and raises the maximum error to 997.

## Local test log

`python3 -B -m unittest -v test_support` passed 2 tests on Python 3.14.2 with synthetic inputs.
