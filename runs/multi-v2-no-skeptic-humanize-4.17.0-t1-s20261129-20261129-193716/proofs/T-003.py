import humanize


def test_mixed_fraction_keeps_whole():
    # docstring: fractional(1.3) -> '1 3/10'
    assert humanize.fractional(1.3) == "1 3/10"


def test_negative_fraction_keeps_sign():
    # negative proper fraction should be '-3/10', not '0 3/10'
    assert humanize.fractional(-0.3) == "-3/10"
