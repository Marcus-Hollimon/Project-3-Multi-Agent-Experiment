import humanize


def test_intcomma_int():
    # docstring: >>> intcomma(1_000_000) -> '1,000,000'
    assert humanize.intcomma(1_000_000) == "1,000,000"
    assert humanize.intcomma(1000) == "1,000"


def test_intcomma_float():
    # docstring: >>> intcomma(1_234_567.25) -> '1,234,567.25'
    assert humanize.intcomma(1_234_567.25) == "1,234,567.25"
