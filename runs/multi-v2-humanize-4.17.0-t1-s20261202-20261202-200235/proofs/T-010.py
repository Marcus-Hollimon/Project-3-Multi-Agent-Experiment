import humanize


def test_rounding_carry_steps_up_suffix():
    # Code comment in naturalsize: when rounding pushes mantissa up to base,
    # step up one suffix so the result reads "1.0 MB".
    assert humanize.naturalsize(999999) == "1.0 MB"
