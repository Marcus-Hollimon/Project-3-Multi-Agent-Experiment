from humanize import fractional


def test_fractional_rounding_up_to_whole_number():
    # fractional docstring: returns "a string representation of a fraction, or a whole
    # number, or a mixed fraction". 1.9999 rounds to 2, so '2' is expected, never the
    # invalid mixed fraction '1 1/1'.
    assert fractional(1.9999) == "2"
    assert fractional(0.9999) == "1"
