import humanize


# Docstring examples: naturalsize(10**34 * 3) == '30000.0 QB' -- values beyond the
# largest suffix (QB) are NOT rejected; they are clamped to QB with a large mantissa.
# By that rule, an even larger int (10**400) must also give a string ending in ' QB'
# rather than raising OverflowError ("Returns: str: Human readable representation").
def test_huge_int_clamped_to_qb():
    out = humanize.naturalsize(10**400)
    assert isinstance(out, str)
    assert out.endswith(" QB")


def test_just_beyond_float_range_clamped_to_qb():
    out = humanize.naturalsize(10**310)
    assert out.endswith(" QB")
