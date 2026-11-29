import humanize


def test_intword_huge_int_returns_str():
    # Docstring: "Returns: str: Friendly text representation as a string, unless the
    # value passed could not be coaxed into an int." A huge int is already an int,
    # and the docstring says googol (100 digits) is supported; it must not raise.
    result = humanize.intword(10**400)
    assert isinstance(result, str)
