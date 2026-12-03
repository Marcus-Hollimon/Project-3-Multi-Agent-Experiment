import humanize


def test_intcomma_finite_string():
    # intcomma docstring: >>> intcomma("1000") -> '1,000'
    assert humanize.intcomma("1000") == "1,000"


def test_intword_inf():
    # _format_not_finite maps +inf to "+Inf" (and -inf to "-Inf")
    assert humanize.intword(float("inf")) == "+Inf"
    assert humanize.intword(float("-inf")) == "-Inf"
