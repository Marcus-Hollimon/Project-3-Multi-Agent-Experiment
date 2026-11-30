import humanize


def test_naturalsize_inf_not_nonsense_unit():
    # Docstring Returns: "Human readable representation of a filesize."
    # Infinity is not a quantity of quettabytes; the library's own convention
    # for infinity (number.py _format_not_finite) is "+Inf".
    result = humanize.naturalsize(float("inf"))
    assert "QB" not in result, result
    assert result == "+Inf"
