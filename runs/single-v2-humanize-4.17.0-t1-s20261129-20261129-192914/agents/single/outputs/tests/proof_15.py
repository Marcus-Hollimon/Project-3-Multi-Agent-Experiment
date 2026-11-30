def test_p():
    # docstring _rounding_by_fmt: "%d" format returns int, rounding formats return float
    from humanize.time import _rounding_by_fmt
    assert _rounding_by_fmt("%.2f", 1.5) == 1.5
    assert _rounding_by_fmt("%d", 3.7) == 3
