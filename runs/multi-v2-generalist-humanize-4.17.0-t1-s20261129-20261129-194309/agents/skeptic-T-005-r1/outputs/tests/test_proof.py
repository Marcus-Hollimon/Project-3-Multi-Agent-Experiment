import humanize


def test_mixed_fraction():
    # docstring: fractional(1.3) -> '1 3/10'
    assert humanize.fractional(1.3) == "1 3/10"


def test_pure_fraction():
    # docstring: fractional(0.3) -> '3/10'
    assert humanize.fractional(0.3) == "3/10"
