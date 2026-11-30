import humanize


def test_intcomma_returns_formatted_string():
    # docstring: intcomma("1000") -> '1,000'; intcomma(1_000_000) -> '1,000,000'
    assert humanize.intcomma("1000") == "1,000"
    assert humanize.intcomma(1_000_000) == "1,000,000"
    # docstring: intcomma(1_234_567.25) -> '1,234,567.25'; Returns: str
    assert humanize.intcomma(1_234_567.25) == "1,234,567.25"
