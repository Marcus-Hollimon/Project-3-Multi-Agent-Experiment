from humanize.time import _rounding_by_fmt


def test_float_format_returns_number():
    # docstring: "%.2f" rounds the value and "we will return a float."
    r = _rounding_by_fmt("%0.2f", 1.5)
    assert r == 1.5 and isinstance(r, float)


def test_int_format_returns_int():
    # docstring: "%d" -> "the returned value will be of type `int`."
    r = _rounding_by_fmt("%d", 1.5)
    assert r == 1 and isinstance(r, int)
