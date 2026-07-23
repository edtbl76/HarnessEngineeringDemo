---
description: Run the harness (tests, then lint) and report pass or fail plainly.
allowed-tools: Bash
---

Run this project's verification loop and report the result honestly.

1. Run the tests: `pytest -q`
2. Run the linter: `ruff check .`

Show any failing output and stop. Do not claim success unless both commands
exit clean. Evidence before assertions.
