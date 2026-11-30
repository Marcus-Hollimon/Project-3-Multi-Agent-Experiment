import humanize


def test_naturalsize_nan_returns_str():
    # Docstring: value (int, float, str); Returns: "str: Human readable representation of a filesize."
    # NaN is a float, so a str must be returned rather than raising ValueError.
    result = humanize.naturalsize(float("nan"))
    assert isinstance(result, str)
