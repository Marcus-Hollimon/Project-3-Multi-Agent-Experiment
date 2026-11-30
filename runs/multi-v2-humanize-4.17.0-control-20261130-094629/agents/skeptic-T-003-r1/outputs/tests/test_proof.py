import humanize


def test_fractional_huge_int():
    # Docstring: returns "a whole number, or the str output of the value, if it could
    # not be converted" -- a huge int should not crash; fractional(1) == '1'.
    assert humanize.fractional(10**400) == str(10**400)
