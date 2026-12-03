import humanize


def test_naturalsize_rounding_carry():
    # Code comment in naturalsize: when the mantissa rounds up to base, step up
    # one suffix so "999999 ... reads '1.0 MB'" rather than '1000.0 kB'.
    assert humanize.naturalsize(999999) == "1.0 MB"
    assert humanize.naturalsize(999950) == "1.0 MB"
