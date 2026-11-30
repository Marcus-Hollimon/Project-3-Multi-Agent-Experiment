from humanize.time import _rounding_by_fmt
def test_p():
    # docstring: returns a number (int for "%d", float for "%.2f"), not the string
    assert _rounding_by_fmt("%.2f", 1.5) == 1.5
    assert isinstance(_rounding_by_fmt("%d", 1.5), int)
