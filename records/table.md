# Reject incomplete pairs before fitting a calibration table

## Proposed decision

Skipping empty fields changes which responses are paired. Preserve exact decimal values and reject the entire malformed table. This rules out partial recovery. Revisit for a separately reviewed import format.

## Discriminating check

A blank row fails and two identical tenths remain two exact fractions.

## Local test log

`python3 -B -m unittest -v test_samples` passed 3 tests on Python 3.14.2 with synthetic inputs.
