import humanize


def test_scientific_huge_int_returns_string():
    # Docstring: "Return number in string scientific notation"; Args: value (int, float, str);
    # Returns: str. A huge int is a valid int and should yield a string, not raise.
    result = humanize.scientific(10**400)
    assert isinstance(result, str)
