# Check a calibration figure against its table

A graph in a copper biosensor report prompted a question. Can a reviewer tell
whether the displayed equation, plotted points and residuals agree with the same
table? This toolkit uses invented, dimensionless inputs. All code, readings and
graphics here belong to a separate demonstration. No original measurements,
biological model or performance claims are included.

![Ten invented readings and their signed residuals](examples/repeated.svg)

## Run the audit

Use Python 3.10 or newer from the project root. No package installation or
network access is needed.

```sh
python3 -B audit.py examples/repeated.csv --at 2 --claim 2 3.4 0.82988 --check examples/repeated.svg
python3 -B -m unittest -v
```

The fitted response at 2 is 7.4. Remove both readings there and refit.
The held-out prediction falls to 7 and the larger error grows from 2.6 to 3.
That difference is visible even though the equation and figure both pass.

Try a counterexample. The next command should exit with status 2 and a caption
mismatch on standard error. It emits no report.

```sh
python3 -B audit.py examples/repeated.csv --claim 2 3.4 1.00000
```

## Read the evidence

| Question | Result for the included fixture | Decision and check |
|---|---|---|
| Are all rows paired? | 10 rows, five input levels | [Table](records/table.md) |
| What did the fit minimize? | Sum of squared vertical errors 16.4 | [Fit](records/fit.md) |
| Do repeats explain all the error? | 10 within levels and 6.4 from their means | [Replicates](records/repeats.md) |
| What varies at x = 2? | Mean SE 0.453, future reading SE 1.502 | [Uncertainty](records/uncertainty.md) |
| What can be checked without extrapolation? | Three interior levels | [Range](records/support.md) |
| Does the printed precision agree? | R² = 200/241 rounds to 0.82988 | [Caption](records/claims.md) |
| Are the plotted points preserved? | Ten observations and ten residual markers | [Figure](records/figure.md) |
| What happens on disagreement? | Failed checks block output | [Command](records/audit.md) |

## Interface and limits

Use small synthetic UTF-8 CSV files with the exact header `x,y`. Each field
accepts an optional sign, one to six digits and optionally a decimal point
followed by one to six digits. No blanks, exponent notation or whitespace.
The parser accepts up to 500 rows and 32,768 characters. Retain repeats only
when they represent separate observations. The software cannot determine
independence. The fit needs three rows and variation on both axes.

The parser passes exact fractions to an unweighted straight-line fit. Each
row counts once. The diagnostics reuse that fit and preserve row order within
each level. JSON encodes exact fractions as strings, counts as integers and
standard errors as floating point numbers. A null estimate or false check
flag means that option was omitted. An edge or skipped holdout has no score.
A successful run establishes consistency for the options supplied. It does
not certify linearity, the quality of an instrument or a usable operating range.

Supply `--at X` for a forward prediction within the observed interval.
Check leverage, gaps and the residual pattern before interpreting it.
Standard errors assume fixed x, independent constant-variance errors and a
linear conditional mean. Curvature, correlated repeats or input error can
invalidate that interpretation. There is no inverse estimation, significance
test, detection threshold or confidence interval.

## Diagnose and recover

If a claim fails, check column order, decimal places and row provenance.
If a drawing fails, preserve the candidate and render to a **new** filename.

```sh
python3 -B audit.py examples/repeated.csv --svg > preview.svg
cmp preview.svg examples/repeated.svg
```

Redirection truncates the target even on failure. Keep input and output
paths distinct. The verifier compares canonical bytes only. A formatting
change can fail and a shared renderer defect can survive. Independent marker
tests cover selected coordinates. Overlapping points may hide counts.
Do not open untrusted graphics to diagnose a mismatch. Check the source
pairs and the JSON first. Stop if the original pairs are missing.
