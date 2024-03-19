# Verify plotted observations and residuals against the table

## Proposed decision

Comparing rendered bytes detects changed labels and markers without parsing supplied graphics. It also rejects harmless formatting. Test independent coordinates to catch shared renderer mistakes. Revisit for multiple formats.

## Discriminating check

For x values 0, 1, 2, 2 the fitted maximum is 70/11. Mapping y = 6 from [2, 70/11] into [262, 90] gives 104.333 pixels. Altered markers fail.

## Local test log

`python3 -B -m unittest -v test_figure` passed 3 tests on Python 3.14.2 with synthetic inputs.
