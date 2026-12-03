import humanize


def test_intcomma_numeric_string():
    # docstring example: intcomma("1000") -> '1,000'
    assert humanize.intcomma("1000") == "1,000"
