"""Total revenue per customer from a sales CSV.

Correct. Every one of the four devils is handled, and test_revenue.py is the
executable proof. The tests are not decoration. They are this codebase's
memory of bugs it already paid for. Change the parsing and the tests are the
spec you still have to satisfy.
"""

import csv
import sys
from collections import defaultdict
from decimal import Decimal


def total_revenue(path):
    """Return {customer: Decimal(total)} for a sales CSV.

    Handles the four devils:
      1. quoted commas   -> the csv module, never str.split(",")
      2. money as float  -> Decimal, so 0.1 + 0.2 is exactly 0.3
      3. a UTF-8 BOM     -> utf-8-sig strips it off the header
      4. whitespace keys -> .strip() folds " Acme, Inc. " into "Acme, Inc."
    """
    totals = defaultdict(lambda: Decimal("0"))
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["customer"].strip()
            totals[name] += Decimal(row["amount"].strip())
    return dict(totals)


def main(path):
    for name, total in total_revenue(path).items():
        print(f"{name}: {total:.2f}")


if __name__ == "__main__":
    main(sys.argv[1])
