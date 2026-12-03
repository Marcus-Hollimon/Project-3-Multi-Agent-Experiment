import humanize


def test_intcomma_string():
    # docstring: >>> intcomma("1000") -> '1,000'
    assert humanize.intcomma("1000") == "1,000"


def test_intcomma_string_float():
    # docstring: >>> intcomma("14308.40", 1) -> '14,308.4'
    assert humanize.intcomma("14308.40", 1) == "14,308.4"
