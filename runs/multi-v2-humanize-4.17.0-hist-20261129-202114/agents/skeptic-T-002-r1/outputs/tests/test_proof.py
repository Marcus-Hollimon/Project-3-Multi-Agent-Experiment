import humanize


def test_fraction_rounding_up_to_whole():
    # docstring: returns "a fraction, or a whole number, or a mixed fraction";
    # fractional(1) -> '1'. 1.9999 is within limit_denominator error of 2,
    # so "1 1/1" (improper) should instead be the whole number '2'.
    assert humanize.fractional(1.9999) == "2"


def test_fraction_rounding_up_to_one():
    # 0.9999 rounds to 1; whole number expected, not "1/1"
    assert humanize.fractional(0.9999) == "1"
