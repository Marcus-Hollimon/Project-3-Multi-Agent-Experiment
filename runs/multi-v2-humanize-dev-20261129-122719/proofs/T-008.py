import humanize


def test_fractional_huge_int_returns_str():
    # docstring: "or the str output of the value, if it could not be converted"
    v = 10**400
    assert humanize.fractional(v) == str(v)
