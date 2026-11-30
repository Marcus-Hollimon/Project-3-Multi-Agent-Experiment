import humanize


def test_naturalsize_rounding_carry():
    # Code comment in naturalsize: when rounding pushes mantissa to base,
    # "step up one suffix so the result reads '1.0 MB'".
    assert humanize.naturalsize(999999) == "1.0 MB"


def test_naturalsize_rounding_carry_binary():
    # Same rule for binary: 1048575 B = 1023.999 KiB -> "1024.0 KiB" should read MiB.
    assert humanize.naturalsize(1048575, True) == "1.0 MiB"
