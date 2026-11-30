import humanize


def test_fractional_keeps_whole_part():
    # docstring: fractional(1.3) -> '1 3/10'
    assert humanize.fractional(1.3) == "1 3/10"


def test_fractional_negative_keeps_whole_part():
    # docstring pattern: whole part then fraction, sign preserved
    assert humanize.fractional(-1.3) == "-1 3/10"
