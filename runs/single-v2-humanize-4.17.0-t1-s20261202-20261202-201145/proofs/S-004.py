import humanize
def test_p():
    # docstring: >>> intcomma("1000") -> '1,000'
    assert humanize.intcomma("1000") == "1,000"
