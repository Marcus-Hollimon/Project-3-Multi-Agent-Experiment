import humanize


def test_pure_fraction():
    # docstring: fractional(0.3) -> '3/10'
    assert humanize.fractional(0.3) == "3/10"
