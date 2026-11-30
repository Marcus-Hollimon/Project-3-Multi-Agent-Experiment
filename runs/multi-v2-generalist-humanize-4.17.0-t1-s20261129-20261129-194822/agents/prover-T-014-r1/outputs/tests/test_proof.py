from humanize.time import _rounding_by_fmt


def test_rounding_float():
    # docstring: 'format which rounds the value, such as "%.2f"... we will return a float.'
    r = _rounding_by_fmt("%0.2f", 1.5)
    assert isinstance(r, float) and r == 1.5


def test_rounding_int():
    # docstring: '"%d" ... returned value will be of type int.'
    r = _rounding_by_fmt("%d", 1.5)
    assert isinstance(r, int) and r == 1
