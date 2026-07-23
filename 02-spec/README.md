# Rung 02: Spec

**What this rung adds:** `test_revenue.py`. The four devils, written down as
five pytest cases. Now "correct" is not a feeling. It is a command that either
passes or fails.

## Run it

```bash
python3 revenue.py sales.csv     # the fixed script
pytest -q                        # the spec
```

## What you'll see

```
Acme, Inc.: 30.10
Globex: 0.30
```

```
.....                                                                    [100%]
5 passed in 0.08s
```

`Acme, Inc.` reads `30.10` now, the whitespace row folded back in where it
belonged. The `.strip()` that rung 01 forgot is here, and more to the point,
`test_whitespace_keys_dedupe` would have caught its absence the instant it
happened. Try it: delete the `.strip()` in `revenue.py` and run `pytest -q`
again. The suite goes red and names the bug.

## The lesson

This is the rung that carries the weight. Look at what each test is:

- `test_quoted_comma_stays_one_field` is a bug someone hit on real vendor data.
- `test_money_is_exact_not_float` is a reconciliation that once came up a penny
  short.
- `test_bom_does_not_corrupt_the_header` is a morning lost to an export nobody
  knew had a BOM.
- `test_whitespace_keys_dedupe` is exactly the silent miscount from rung 01.

The tests are scar tissue. Each one exists because this codebase paid for the
lesson once and refused to pay twice. That is the part you cannot buy. You can
rent a model that writes tests; you cannot download the four specific failures
that taught *this* project what to guard. That history is yours, and the suite
is where it lives. (Paper scale: **code**.)

## Try it yourself on your subscription

Open Claude Code in this folder and say: **"Make the tests pass."** With
`CLAUDE.md` and `test_revenue.py` both present, the agent now has a target it
can check itself against instead of a vibe. That is the shift from asking for
code to specifying it.

Next: [`../03-loop`](../03-loop) stops you from running the check by hand.
