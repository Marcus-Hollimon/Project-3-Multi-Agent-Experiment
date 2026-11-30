import humanize
def test_p():
    # docstring: fractional(1.3) -> "1 3/10"
    assert humanize.fractional(1.3) == "1 3/10"
