import humanize


def test_ordinal_huge_int():
    # docstring: "Works for any integer or anything int() will turn into an integer"
    assert humanize.ordinal(10**400) == str(10**400) + "th"


def test_ordinal_huge_digit_string():
    # same contract: int('1'*400) is an integer; ends in 11 -> "th"
    assert humanize.ordinal("1" * 400) == "1" * 400 + "th"
