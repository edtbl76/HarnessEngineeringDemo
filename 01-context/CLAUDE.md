# Conventions for this project

Claude Code reads this file automatically. It is the standing context every
change here inherits. When you write or modify code, follow these rules.

## Parsing CSVs

- Use the `csv` module. Never `str.split(",")`. A field like `"Acme, Inc."`
  carries a comma inside quotes and will shred if you split it by hand.
- Open CSV files with `encoding="utf-8-sig"`. Our exports carry a UTF-8 BOM,
  and without this the first column name arrives as `﻿customer` and every
  header lookup fails.

## Money

- Money is `Decimal`, never `float`. `0.1 + 0.2` is not `0.3`, and the people
  who reconcile the books will find the drift before you do.
