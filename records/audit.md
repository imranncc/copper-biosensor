# Audit a table, caption and figure in one local command

## Proposed decision

Separate manual checks can mix versions. Use one parsed table and emit a report only after requested checks pass. This sacrifices partial results. Revisit for batch processing with per-table status.

## Discriminating check

The fixture yields R² 200/241 and center holdout error 3. A false claim exits 2 with empty stdout. Rendering reproduces the saved bytes.

## Local test log

`python3 -B -m unittest -v test_audit` passed 3 tests on Python 3.14.2 with synthetic inputs.
