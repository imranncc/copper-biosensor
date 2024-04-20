"""Print one checked report or emit only an SVG."""
import argparse
import json
from pathlib import Path
import sys
from claims import discrepancies
from figure import draw, verify
from fit import fit
from repeats import partition
from samples import number, parse
from support import holdouts
from uncertainty import estimate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    parser.add_argument("--at", help="dimensionless interpolation input")
    parser.add_argument("--claim", nargs=3, metavar=("SLOPE", "OFFSET", "R2"))
    parser.add_argument("--check", type=Path, help="canonical SVG")
    parser.add_argument("--svg", action="store_true")
    args = parser.parse_args()
    try:
        with args.table.open(encoding="utf-8", newline="") as stream:
            rows = parse(stream.read(32769))
        result = fit(rows)
        if args.claim:
            bad = discrepancies(rows, *args.claim)
            if bad:
                raise ValueError("caption mismatch: " + ", ".join(bad))
        if args.check:
            with args.check.open("rb") as stream:
                verify(rows, stream.read(2_000_001))
        query = estimate(rows, number(args.at)) if args.at is not None else None
        if args.svg:
            sys.stdout.buffer.write(draw(rows).encode())
            return
        report = dict(n=len(rows), fit=result._asdict(), repeats=partition(rows),
                      interval=[min(x for x, _ in rows), max(x for x, _ in rows)],
                      holdouts=holdouts(rows), estimate=query,
                      caption_checked=bool(args.claim), figure_checked=bool(args.check))
        print(json.dumps(report, indent=2, default=str, allow_nan=False))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
