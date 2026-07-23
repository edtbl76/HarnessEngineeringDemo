# Rung 04: The org

**What this rung adds:** the harness stops being one person's and becomes the
team's. A review subagent and a shared skill, both in `.claude/`, that carry
this codebase's hard-won judgment to everyone who works here and every agent
they run.

## What's here

Everything from rung 03, plus:

- `.claude/agents/reviewer.md` is a subagent that reviews changes against the
  four devils and runs the spec before it signs off. Sign-off stops depending
  on whether the reviewer happened to remember all four.
- `.claude/skills/money-math/SKILL.md` packages "how we do money and CSV
  parsing here" so any task that touches money inherits the rules without
  anyone reciting them.

## Run it

The objective proof is unchanged and still free:

```bash
pytest -q
```

The new pieces run on your subscription inside Claude Code:

- ask Claude Code to **review the revenue code**, and it hands off to the
  `reviewer` subagent, which walks the four devils and runs the tests.
- start any money or CSV task and the **`money-math` skill** supplies the
  conventions automatically, so a newcomer's first change inherits lessons they
  were never in the room for.

## The lesson

Rung 03 was a loop one engineer could run. This rung makes the loop
institutional. The reviewer encodes what a careful teammate would check. The
skill encodes what the team knows. Neither is a document that rots in a wiki;
both are live, invoked at the moment of work.

And this is where the paper's hardest claim lands. A competitor can hire your
engineer. They cannot hire the reviewer that knows *your* four bugs, or the
skill that carries *your* export quirks, because those were not bought. They
accreted, one bad morning at a time, and they live in artifacts that only make
sense on top of the history that produced them. The model is a commodity. The
loop is a practice. This, the accumulated judgment of an organization, is the
part that cannot be downloaded at any scale. (Paper scale: **org**.)

You reached the top. Back to the [start](../README.md).
