import humanize


def test_fractional_below_one():
    # docstring: >>> fractional(0.3) -> '3/10'
    assert humanize.fractional(0.3) == "3/10"


def test_fractional_negative_below_one():
    # sign must be kept (docstring shows -1.3 -> '-1 3/10'; by analogy -0.3 -> '-3/10')
    assert humanize.fractional(-0.3) == "-3/10"
