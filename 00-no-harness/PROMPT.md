# The prompt that produced `revenue.py`

This is the whole harness at rung 00. One sentence, no context, no spec, no
check. Exactly what a quick ask looks like on a Tuesday.

> Write me a quick Python script that totals revenue per customer from a CSV.
> The columns are `customer` and `amount`. Just needs to work.

That is it. No mention of quoted fields, no mention of how money should be
represented, no mention of the BOM our exports carry, no mention of whitespace.
The model cannot honor details it was never told about and is never checked
against. `revenue.py` is a plausible answer to this prompt. It is also wrong.

Run it and see.
