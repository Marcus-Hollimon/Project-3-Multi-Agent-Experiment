import humanize


def test_positive_inf():
    # _format_not_finite: positive infinity is meant to be formatted as "+Inf"
    assert humanize.intword(float("inf")) == "+Inf"
    assert humanize.intcomma(float("inf")) == "+Inf"


def test_negative_inf():
    # negative infinity is meant to be "-Inf" (only -inf should hit that branch)
    assert humanize.intword(float("-inf")) == "-Inf"
