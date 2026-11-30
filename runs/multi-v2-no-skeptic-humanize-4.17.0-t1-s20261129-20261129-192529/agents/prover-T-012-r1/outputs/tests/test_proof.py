from humanize.time import _rounding_by_fmt


def test_int_format_returns_int():
    # docstring: "%d" truncating format -> returned value of type int
    r = _rounding_by_fmt("%d", 3.7)
    assert r == 3 and isinstance(r, int)


def test_float_format_returns_float():
    # docstring: rounding formats such as "%.2f" -> we will return a float
    r = _rounding_by_fmt("%.2f", 1.5)
    assert r == 1.5 and isinstance(r, float)
