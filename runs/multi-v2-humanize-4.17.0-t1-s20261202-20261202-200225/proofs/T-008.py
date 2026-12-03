import humanize


def test_fractional_below_one():
    # docstring: >>> fractional(0.3) -> '3/10'
    assert humanize.fractional(0.3) == "3/10"
    # implied by same pattern: 1/3 -> '1/3'
    assert humanize.fractional(float(1 / 3)) == "1/3"
