import humanize


def test_intcomma_int():
    # docstring: intcomma(1000) style -> '1,000'; Returns: str
    assert humanize.intcomma(1000) == "1,000"


def test_intcomma_str_and_ndigits():
    # docstring: intcomma("14308.40", 1) -> '14,308.4'
    assert humanize.intcomma("14308.40", 1) == "14,308.4"
    assert humanize.intcomma(1234567) == "1,234,567"
