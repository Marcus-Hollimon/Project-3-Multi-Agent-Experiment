import humanize


def test_intcomma_inserts_commas():
    # docstring: intcomma("1000") -> '1,000'; intcomma(1_000_000) -> '1,000,000'
    assert humanize.intcomma("1000") == "1,000"
    assert humanize.intcomma(1_000_000) == "1,000,000"
    # docstring: intcomma(1234.5454545, 2) -> '1,234.55'
    assert humanize.intcomma(1234.5454545, 2) == "1,234.55"
