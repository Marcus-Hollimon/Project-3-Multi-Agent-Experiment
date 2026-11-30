import humanize
def test_p():
    # docstring: intword("12400") -> "12.4 thousand"; 1000 starts thousands (only values below, e.g. "100", are plain)
    assert humanize.intword(1000) == "1.0 thousand"
