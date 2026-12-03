from humanize.time import _rounding_by_fmt


def test_rounding_returns_float():
    # docstring: rounding formats like "%.2f" return a float
    r = _rounding_by_fmt("%0.2f", 1.5)
    assert r == 1.5 and isinstance(r, float)


def test_truncating_returns_int():
    # docstring: "%d" returns an int
    r = _rounding_by_fmt("%d", 3.7)
    assert r == 3 and isinstance(r, int)
