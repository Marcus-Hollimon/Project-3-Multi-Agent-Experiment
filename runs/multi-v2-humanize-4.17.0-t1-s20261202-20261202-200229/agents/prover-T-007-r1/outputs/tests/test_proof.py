import humanize


def test_positive_infinity_is_plus_inf():
    # _format_not_finite handles infinite cases as "+Inf" for +inf, "-Inf" for -inf
    assert humanize.ordinal(float("inf")) == "+Inf"


def test_negative_infinity_is_minus_inf():
    assert humanize.ordinal(float("-inf")) == "-Inf"
