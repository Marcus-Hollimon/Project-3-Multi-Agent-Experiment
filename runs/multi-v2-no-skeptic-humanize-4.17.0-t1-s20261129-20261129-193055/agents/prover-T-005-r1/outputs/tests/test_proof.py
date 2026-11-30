import humanize


def test_fractional_zero_whole_part():
    # docstring example: fractional(0.3) -> '3/10'
    assert humanize.fractional(0.3) == "3/10"
