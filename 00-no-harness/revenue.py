"""Total revenue per customer from a sales CSV.

This is the ungoverned one-shot: no conventions, no tests, no verification.
It is exactly the kind of code you get when you ask for a quick script and
ship whatever comes back. Run it and see what happens.
"""

import sys


def main(path):
    totals = {}
    with open(path) as f:
        lines = f.read().splitlines()
    for line in lines[1:]:  # skip the header
        if not line:
            continue
        name, amount = line.split(",")  # devil: a quoted comma splits into 3 parts
        totals[name] = totals.get(name, 0.0) + float(amount)  # devil: float money
    for name, total in totals.items():
        print(f"{name}: {total}")


if __name__ == "__main__":
    main(sys.argv[1])
