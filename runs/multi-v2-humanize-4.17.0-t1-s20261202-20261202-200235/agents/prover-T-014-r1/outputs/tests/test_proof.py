from humanize.time import _rounding_by_fmt


def test_float_fmt():
    # docstring: "%.2f" rounds and "we will return a float"
    r = _rounding_by_fmt("%0.2f", 1.5)
    assert r == 1.5 and isinstance(r, float)


def test_int_fmt():
    # docstring: "%d" -> returned value will be of type int
    r = _rounding_by_fmt("%d", 3.7)
    assert r == 3 and isinstance(r, int)
