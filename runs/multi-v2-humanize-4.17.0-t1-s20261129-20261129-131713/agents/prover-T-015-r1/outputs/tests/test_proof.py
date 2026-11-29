import humanize


def test_negative_infinity_not_empty():
    # _format_not_finite docstring: "handle infinite and nan cases"; +inf -> "+Inf",
    # nan -> "NaN". By symmetry -inf must be rendered as "-Inf", not "".
    for f in (humanize.intword, humanize.scientific, humanize.intcomma):
        assert f(float("inf")) == "+Inf"
        assert f(float("-inf")) == "-Inf", f.__name__
