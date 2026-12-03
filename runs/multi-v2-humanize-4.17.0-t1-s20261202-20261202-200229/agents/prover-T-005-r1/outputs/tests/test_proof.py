import humanize


def test_rounding_carry():
    # Code comment: 999999 "formats to 1000.0 kB ... step up one suffix so the result reads '1.0 MB'"
    assert humanize.naturalsize(999999) == "1.0 MB"
