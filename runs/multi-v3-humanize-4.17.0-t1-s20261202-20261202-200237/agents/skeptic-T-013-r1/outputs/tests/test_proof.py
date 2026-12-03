from humanize.time import _rounding_by_fmt


def test_float_format_returns_float():
    # docstring: 'such as "%.2f" ... we will return a float'
    r = _rounding_by_fmt("%0.2f", 1.234)
    assert r == 1.23 and isinstance(r, float)


def test_int_format_returns_int():
    # docstring: '"%d" ... the returned value will be of type int'
    r = _rounding_by_fmt("%d", 3.7)
    assert r == 3 and isinstance(r, int)
