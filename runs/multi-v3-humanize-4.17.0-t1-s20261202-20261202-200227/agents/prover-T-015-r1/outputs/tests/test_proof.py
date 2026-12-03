import humanize


def test_rounding_carry():
    # In-code comment: when rounding pushes the mantissa up to base, step up
    # one suffix so the result reads "1.0 MB".
    assert humanize.naturalsize(999999) == "1.0 MB"


def test_rounding_carry_binary():
    # 1048575 bytes = 1023.999 KiB -> rounds to 1024.0, should step up.
    assert humanize.naturalsize(1048575, True) == "1.0 MiB"
