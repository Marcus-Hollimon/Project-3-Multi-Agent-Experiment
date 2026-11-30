import humanize


def test_intcomma_returns_formatted_string():
    # docstring: intcomma("1000") -> '1,000'; Returns: str with commas every three digits
    assert humanize.intcomma(1000) == "1,000"
    assert humanize.intcomma("1000") == "1,000"
    assert humanize.intcomma(1234567) == "1,234,567"
