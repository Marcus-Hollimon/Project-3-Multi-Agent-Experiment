import humanize


def test_naturalsize_rounding_carry():
    # Source comment in naturalsize: 999999 is 999.999 kB, which formats to
    # "1000.0 kB"; "step up one suffix so the result reads '1.0 MB'".
    assert humanize.naturalsize(999999) == "1.0 MB"
