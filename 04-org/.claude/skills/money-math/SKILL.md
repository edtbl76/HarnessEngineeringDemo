---
name: money-math
description: How this team parses customer CSVs and handles money. Use when reading, summing, formatting, or writing monetary values, or when parsing a customer sales CSV.
allowed-tools: Bash
---

# Money math, the way this team does it

Every rule below exists because we shipped the bug once. This skill is the
institutional version of that memory: not one person's habit, but the team's,
packaged so anyone (and any agent) inherits it.

- Parse CSVs with the `csv` module. Never `str.split(",")`. A field like
  `"Acme, Inc."` has a comma inside quotes and will shred.
- Money is `Decimal`, never `float`. `0.1 + 0.2` is not `0.3`.
- Open CSVs with `encoding="utf-8-sig"` so a UTF-8 BOM does not rename the
  first column.
- Normalize customer keys with `.strip()` so `" Acme, Inc. "` folds into
  `"Acme, Inc."`.

The canonical, correct implementation is `revenue.py`. The executable version
of this list is `test_revenue.py`. If you change parsing or math, the tests are
the spec you still have to satisfy. Run `pytest -q` and do not report success
until it is green.
