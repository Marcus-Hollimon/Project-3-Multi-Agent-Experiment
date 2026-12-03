import humanize


def test_positive_inf():
    # _format_not_finite code branches: "+Inf" for positive infinity, "-Inf" for negative.
    assert humanize.ordinal(float("inf")) == "+Inf"


def test_negative_inf():
    assert humanize.ordinal(float("-inf")) == "-Inf"
