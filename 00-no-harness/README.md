# Rung 00: No harness

**What this rung has:** a model and a one-line prompt. Nothing else. No
conventions, no tests, no verification. This is the control.

## Run it

```bash
python3 revenue.py sales.csv
```

## What you'll see

```
Traceback (most recent call last):
  File "revenue.py", line 25, in <module>
    main(sys.argv[1])
  File "revenue.py", line 18, in main
    name, amount = line.split(",")  # devil: a quoted comma splits into 3 parts
ValueError: too many values to unpack (expected 2)
```

It does not even run. The very first customer, `"Acme, Inc."`, has a comma
inside quotes, and `str.split(",")` shears it into three pieces. The script
dies on line one of real data.

## The lesson

The model is not the problem here. The model did a fine job answering the
question it was asked. The problem is that nobody governed the question. There
was no place to write down "our data has quoted fields," no test to catch it,
no loop to run the test. The prompt was the entire harness, and the prompt knew
nothing.

This is the model you rent. Capable, fast, and completely unaware of the
details that make your data yours. Everything from here up is the part you
build. (Paper scale: **code**.)

## Try it yourself on your subscription

Open Claude Code in this folder and paste the prompt from `PROMPT.md`. Look at
what comes back. It will be competent and it will not know about your commas,
your money type, your BOM, or your whitespace, because you did not tell it and
nothing here checks. That gap is the whole point of the climb.

Next: [`../01-context`](../01-context) adds the first layer, conventions.
