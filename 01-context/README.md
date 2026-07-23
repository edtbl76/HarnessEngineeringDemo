# Rung 01: Context

**What this rung adds:** a `CLAUDE.md`. Standing conventions the agent inherits
on every change: use the `csv` module, read with `utf-8-sig`, keep money in
`Decimal`. Three of the four devils are named here.

## Run it

```bash
python3 revenue.py sales.csv
```

## What you'll see

```
Acme, Inc.: 30.00
 Acme, Inc. : 0.10
Globex: 0.30
```

It runs now. No crash, clean-looking numbers, a total for every customer. Ship
it, right?

Look closer. `Acme, Inc.` should be `30.10`. It reads `30.00`. The missing ten
cents is sitting one line down under ` Acme, Inc. `, a second bucket created by
the leading and trailing spaces on one row. The conventions caught the quoted
comma, the BOM, and the float math. They said nothing about normalizing keys,
so the whitespace slipped through, split the customer in two, and undercounted
the real one.

## The lesson

This is the dangerous rung, not rung 00. Rung 00 failed loudly and you knew.
This one succeeds quietly and you do not. It runs, it looks right, it is wrong,
and there is nothing in the folder that will ever tell you. That silence is
what the paper calls comprehension debt: output you accepted without a way to
know whether it was correct.

Context is worth a great deal. Context is not verification. Conventions tell
the agent how you like things done; they do not check that it happened. For
that you need the next rung. (Paper scale: **code**.)

## Try it yourself on your subscription

Open Claude Code in this folder and ask for the same revenue script. Because
`CLAUDE.md` is here, the answer will be visibly better than rung 00. It will
still have no reason to normalize whitespace, because you documented three
devils and forgot the fourth. Watch a real convention change real output, and
watch the gap that documentation alone cannot close.

Next: [`../02-spec`](../02-spec) makes the check executable.
