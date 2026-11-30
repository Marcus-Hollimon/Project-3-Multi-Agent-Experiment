import humanize


def test_mixed():
    # docstring: fractional(1.3) -> '1 3/10'
    assert humanize.fractional(1.3) == "1 3/10"


def test_less_than_one():
    # docstring: fractional(0.3) -> '3/10'
    assert humanize.fractional(0.3) == "3/10"
