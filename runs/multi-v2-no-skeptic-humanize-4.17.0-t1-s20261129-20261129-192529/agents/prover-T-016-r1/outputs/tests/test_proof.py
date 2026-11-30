import humanize


def test_negative_infinity_not_empty():
    # _format_not_finite docstring: "Utility function to handle infinite and nan cases."
    # +inf -> "+Inf", NaN -> "NaN"; by symmetry -inf must be "-Inf", not "".
    assert humanize.intword(float("+inf")) == "+Inf"
    assert humanize.intword(float("-inf")) == "-Inf"
