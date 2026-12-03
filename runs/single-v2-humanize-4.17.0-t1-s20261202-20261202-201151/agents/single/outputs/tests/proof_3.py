from humanize import intcomma
def test_x():
    # docstring: intcomma("1000") -> "1,000"
    assert intcomma("1000") == "1,000"
