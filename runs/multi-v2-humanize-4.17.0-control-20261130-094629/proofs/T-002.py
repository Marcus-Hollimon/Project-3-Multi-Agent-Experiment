import humanize

def test_apnumber_huge_int():
    # docstring: "Otherwise, the number. This always returns a string"
    n = 10**400
    assert humanize.apnumber(n) == str(n)
