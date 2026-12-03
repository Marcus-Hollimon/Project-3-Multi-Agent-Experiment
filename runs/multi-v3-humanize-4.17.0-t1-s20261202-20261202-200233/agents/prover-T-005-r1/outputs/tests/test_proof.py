import humanize


def test_fractional_proper_fraction():
    # docstring: >>> fractional(0.3) -> '3/10'
    assert humanize.fractional(0.3) == "3/10"


def test_fractional_negative_proper_fraction():
    # docstring: proper fractions have no whole part; sign must be kept
    assert humanize.fractional(-0.3) == "-3/10"
