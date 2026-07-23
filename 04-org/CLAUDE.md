# Conventions for this project

Claude Code reads this file automatically. When you write or modify code, follow
these rules.

## Parsing CSVs

- Use the `csv` module. Never `str.split(",")`. A field like `"Acme, Inc."`
  carries a comma inside quotes and will shred if you split it by hand.
- Open CSV files with `encoding="utf-8-sig"`. Our exports carry a UTF-8 BOM,
  and without this the first column name arrives as `﻿customer`.

## Money

- Money is `Decimal`, never `float`. `0.1 + 0.2` is not `0.3`.

## Customer keys

- Normalize customer names with `.strip()` before using them as keys.
  `" Acme, Inc. "` and `"Acme, Inc."` are the same customer, not two.

## Verification

- `test_revenue.py` is the spec. Run `pytest -q` before you call anything done.
  If you change the parsing, the tests are what you must still satisfy. Do not
  claim the work is finished until they pass.
