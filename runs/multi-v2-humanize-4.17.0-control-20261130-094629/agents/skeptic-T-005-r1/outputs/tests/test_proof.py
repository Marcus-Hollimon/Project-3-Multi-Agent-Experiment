import humanize


def test_intword_huge_int_returns_string():
    # Docstring: "Supports up to decillion and googol (100 digits)"; Returns "Friendly text
    # representation as a string, unless the value ... could not be coaxed into an int".
    # Either way a str is returned, never an exception.
    assert isinstance(humanize.intword(10**400), str)
