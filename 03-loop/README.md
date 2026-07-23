# Rung 03: The loop

**What this rung adds:** the check runs itself. A `/verify` slash command and a
`PostToolUse` hook, both in `.claude/`, so the spec from rung 02 fires without
you remembering to type `pytest`.

## What's here

- `.claude/commands/verify.md` gives you `/verify`: run the tests, then the
  linter, and refuse to report success unless both pass.
- `.claude/settings.json` registers a hook that runs `pytest -q` automatically
  after Claude Code edits or writes any file.

Both are plain Claude Code surfaces. Both run on your subscription. Neither
costs an API token.

## Run it

The tests still run by hand exactly as before:

```bash
pytest -q
```

The point of this rung is what happens when Claude Code is driving. Open Claude
Code in this folder and:

- type **`/verify`** to run the whole check on demand, or
- ask it to change `revenue.py`, and watch the `PostToolUse` hook run the tests
  the moment the edit lands. Break something and the loop tells the agent
  before it tells you.

## The lesson

Rung 02 gave you a spec. A spec you have to remember to run is a spec you will
eventually forget to run, usually on the day it mattered. This rung closes the
loop so the agent grades itself against your tests continuously, without
supervision, without a human in the path for the routine case.

Notice what did and did not transfer. The loop mechanism is generic. Anyone can
copy a hook and a slash command. What does not transfer is the judgment sitting
inside the loop: *which* tests, guarding *which* failures, learned from *which*
bad mornings. A teammate can read this loop and understand it in a minute. They
could not have written the four tests it runs, because they did not live the
four bugs. The loop is legible; the craft that filled it is not. (Paper scale:
**people**.)

Next: [`../04-org`](../04-org) turns one person's loop into the team's.
