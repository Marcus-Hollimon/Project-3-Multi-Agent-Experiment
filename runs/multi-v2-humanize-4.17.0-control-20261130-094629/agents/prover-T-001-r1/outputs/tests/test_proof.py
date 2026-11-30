import humanize


def test_ordinal_huge_int():
    # docstring: "Works for any integer or anything int() will turn into an integer."
    # 10**400 is an integer ending in 0 -> "th" suffix.
    assert humanize.ordinal(10**400) == str(10**400) + "th"
