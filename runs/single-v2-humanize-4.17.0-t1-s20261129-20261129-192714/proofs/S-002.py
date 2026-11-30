import humanize
def test_intcomma():
    # docstring: intcomma("1000") -> '1,000'
    assert humanize.intcomma("1000") == "1,000"
    assert humanize.intcomma(1_000_000) == "1,000,000"
