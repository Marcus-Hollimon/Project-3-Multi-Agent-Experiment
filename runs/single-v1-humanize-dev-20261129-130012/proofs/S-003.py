import humanize


def test_intword_1000_is_thousand():
    # Docstring: intword("12400") -> '12.4 thousand'; thousands are converted, 1000 is 1.0 thousand
    # (intword(1000000) -> '1.0 million' shows the boundary value itself converts).
    assert humanize.intword(1000) == "1.0 thousand"
