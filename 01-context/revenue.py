"""Total revenue per customer from a sales CSV.

This version was written with the conventions in CLAUDE.md in front of it:
use the csv module, use Decimal for money, read with utf-8-sig so a BOM does
not corrupt the header. Three of the four devils are handled.

It runs. It prints a number. The number is wrong, and nothing here will tell
you that. Read CLAUDE.md, then run it, then compare to expected.txt.
"""

import csv
import sys
from decimal import Decimal


def main(path):
    totals = {}
    with open(path, newline="", encoding="utf-8-sig") as f:  # BOM handled
        reader = csv.DictReader(f)  # quoted commas handled
        for row in reader:
            name = row["customer"]  # NOT normalized: " Acme, Inc. " != "Acme, Inc."
            totals[name] = totals.get(name, Decimal("0")) + Decimal(row["amount"])
    for name, total in totals.items():
        print(f"{name}: {total}")


if __name__ == "__main__":
    main(sys.argv[1])
