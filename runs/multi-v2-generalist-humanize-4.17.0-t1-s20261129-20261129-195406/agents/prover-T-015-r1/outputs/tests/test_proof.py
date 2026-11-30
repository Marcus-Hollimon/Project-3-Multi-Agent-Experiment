import humanize


def test_intword_1000_is_thousand():
    # Docstring: intword("12400") -> '12.4 thousand'; 1_000_000 -> '1.0 million'.
    # By the same pattern 1000 is exactly one thousand -> '1.0 thousand'.
    assert humanize.intword(1000) == "1.0 thousand"
