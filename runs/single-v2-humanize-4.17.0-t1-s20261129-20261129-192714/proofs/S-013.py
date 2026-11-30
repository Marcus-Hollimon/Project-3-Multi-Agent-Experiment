from humanize.time import _rounding_by_fmt
def test_round():
    # doc: "%d"-like formats return int, rounding formats return float
    assert _rounding_by_fmt("%0.2f", 1.5) == 1.5
    assert isinstance(_rounding_by_fmt("%d", 1.5), int)
