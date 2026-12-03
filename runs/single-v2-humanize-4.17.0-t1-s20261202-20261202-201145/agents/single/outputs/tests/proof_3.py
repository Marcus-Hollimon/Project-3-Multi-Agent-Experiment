import humanize
def test_p():
    # positive infinity should be reported as "+Inf" (number.py _format_not_finite)
    assert humanize.intword(float("inf")) == "+Inf"
