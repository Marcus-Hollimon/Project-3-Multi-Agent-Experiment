import humanize


def test_intword_huge_int_returns_string():
    # docstring: "Returns: str: Friendly text representation as a string" and
    # supports up to googol; a huge int must not crash with OverflowError.
    result = humanize.intword(10**400)
    assert isinstance(result, str)
