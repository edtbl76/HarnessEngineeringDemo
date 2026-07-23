"""The spec, made executable.

Each test is one of the four devils this codebase has paid for. This is the
part of the harness you cannot buy: it encodes what went wrong here, on this
data, and refuses to let it happen again.
"""

from decimal import Decimal
from pathlib import Path

from revenue import total_revenue

FIXTURE = Path(__file__).parent / "sales.csv"


def test_totals_are_correct():
    assert total_revenue(FIXTURE) == {
        "Acme, Inc.": Decimal("30.10"),
        "Globex": Decimal("0.30"),
    }


def test_quoted_comma_stays_one_field():
    # "Acme, Inc." is one customer, not "Acme" plus " Inc."
    assert "Acme, Inc." in total_revenue(FIXTURE)


def test_money_is_exact_not_float():
    # 0.10 + 0.20 must be exactly 0.30, never 0.30000000000000004
    assert total_revenue(FIXTURE)["Globex"] == Decimal("0.30")


def test_bom_does_not_corrupt_the_header():
    # a UTF-8 BOM on line 1 must not leak into any customer key
    assert all("\ufeff" not in name for name in total_revenue(FIXTURE))


def test_whitespace_keys_dedupe():
    # " Acme, Inc. " folds into "Acme, Inc." instead of forming a second bucket
    totals = total_revenue(FIXTURE)
    assert " Acme, Inc. " not in totals
    assert totals["Acme, Inc."] == Decimal("30.10")
