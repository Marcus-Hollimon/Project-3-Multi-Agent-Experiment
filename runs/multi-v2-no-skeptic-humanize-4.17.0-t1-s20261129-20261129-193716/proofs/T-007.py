import humanize


def test_intword_1000_is_thousand():
    # Docstring: intword("1000000") -> '1.0 million' (value at threshold gets the unit),
    # intword("12400") -> '12.4 thousand'; by the same pattern 1000 -> '1.0 thousand'.
    assert humanize.intword(1000) == "1.0 thousand"
    assert humanize.intword(1000) == humanize.intword(1001)
