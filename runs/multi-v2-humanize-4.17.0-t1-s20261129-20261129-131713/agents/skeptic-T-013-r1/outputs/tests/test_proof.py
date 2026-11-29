from humanize.time import _rounding_by_fmt


def test_int_for_truncating_format():
    # docstring: "%d" -> returned value will be of type int
    r = _rounding_by_fmt("%d", 1.5)
    assert r == 1 and isinstance(r, int)


def test_float_for_rounding_format():
    # docstring: "%.2f" -> we will return a float
    r = _rounding_by_fmt("%0.2f", 1.5)
    assert r == 1.5 and isinstance(r, float)
