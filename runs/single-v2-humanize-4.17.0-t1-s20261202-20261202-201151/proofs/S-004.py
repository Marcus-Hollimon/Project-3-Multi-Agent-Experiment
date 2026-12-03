from humanize import fractional
def test_x():
    # docstring: fractional(0.3) -> "3/10"
    assert fractional(0.3) == "3/10"
