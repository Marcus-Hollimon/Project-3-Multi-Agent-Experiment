from humanize.time import _rounding_by_fmt


def test_float_return():
    # docstring: formats that round, like "%.2f", "we will return a float"
    r = _rounding_by_fmt("%.2f", 1.5)
    assert isinstance(r, float) and r == 1.5


def test_int_return():
    # docstring: "%d" truncates -> "returned value will be of type int"
    r = _rounding_by_fmt("%d", 1.7)
    assert isinstance(r, int) and r == 1
