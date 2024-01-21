"""Strict, small tables of invented dimensionless values."""
import csv
import re
from fractions import Fraction
from io import StringIO

NUMBER = re.compile(r'[+-]?[0-9]{1,6}(?:\.[0-9]{1,6})?')


def number(text):
    if not NUMBER.fullmatch(text):
        raise ValueError("expected a decimal with up to six digits on each side")
    return Fraction(text)


def parse(text):
    if len(text) > 32768:
        raise ValueError("table too large")
    reader = csv.reader(StringIO(text), strict=True)
    try:
        if next(reader, None) != ['x', 'y']:
            raise ValueError("expected header x,y")
        rows = []
        for fields in reader:
            if len(fields) != 2:
                raise ValueError(f"line {reader.line_num}: expected two fields")
            try:
                rows.append(tuple(map(number, fields)))
            except ValueError as error:
                raise ValueError(f"line {reader.line_num}: {error}") from error
            if len(rows) > 500:
                raise ValueError("limit is 500 observations")
    except csv.Error as error:
        raise ValueError("invalid CSV") from error
    if not rows:
        raise ValueError("missing observations")
    return tuple(rows)
