import humanize


def test_fractional_zero_whole_part():
    # docstring: >>> fractional(0.3) -> '3/10'
    assert humanize.fractional(0.3) == "3/10"
    # docstring: fractional(float(1/3)) -> '1/3'
    assert humanize.fractional(float(1 / 3)) == "1/3"
