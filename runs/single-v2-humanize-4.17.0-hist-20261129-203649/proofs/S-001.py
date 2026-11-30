from humanize import fractional


def test_fractional_mixed_fraction_never_has_unit_fraction_part():
    # number.py fractional docstring: returns "a string representation of a fraction,
    # or a whole number, or a mixed fraction". 1.9999 rounds (denominator limit 1000)
    # to a whole number, so a whole number '2' is implied; "1 1/1" is not a valid mixed fraction.
    assert fractional(1.9999) == "2"
