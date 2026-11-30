from humanize.time import _rounding_by_fmt


def test_float_returned_for_rounding_format():
    # docstring: "If we are using a format which rounds the value, such as "%.2f"..., we will return a float."
    r = _rounding_by_fmt("%0.2f", 1.5)
    assert isinstance(r, float) and r == 1.5


def test_int_returned_for_truncating_format():
    # docstring: "format which truncates the value, such as "%d"... returned value will be of type int"
    r = _rounding_by_fmt("%d", 1.5)
    assert isinstance(r, int) and r == 1
