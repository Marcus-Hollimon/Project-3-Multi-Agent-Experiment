import humanize


def test_rounding_carry():
    # Code comment in naturalsize: 999999 formats to "1000.0 kB", so the result should read "1.0 MB".
    assert humanize.naturalsize(999999) == "1.0 MB"


def test_rounding_carry_binary():
    # Same rule for base 1024: 1048575 B is 1023.999 KiB -> "1024.0 KiB" should step up to MiB.
    assert humanize.naturalsize(1048575, binary=True) == "1.0 MiB"
