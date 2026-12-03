import humanize


def test_positive_inf():
    # _format_not_finite: "+Inf" for positive infinity (branch is clearly intended)
    assert humanize.intcomma(float("inf")) == "+Inf"
    assert humanize.ordinal(float("inf")) == "+Inf"


def test_negative_inf():
    # "-Inf" for negative infinity; must not be empty
    assert humanize.intcomma(float("-inf")) == "-Inf"
