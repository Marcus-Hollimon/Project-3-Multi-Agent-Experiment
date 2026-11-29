import pytest
import humanize


# Docstring: "Returns: str: Human readable representation of a filesize."
# Args say value is (int, float, str), so any int / float should yield a str.
def test_huge_int_returns_str():
    assert isinstance(humanize.naturalsize(10**400), str)


def test_nan_returns_str():
    assert isinstance(humanize.naturalsize(float("nan")), str)
