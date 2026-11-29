import humanize


def test_intword_1000_is_thousand():
    # Docstring: intword("12400") -> '12.4 thousand'; "1000000" -> '1.0 million'.
    # By the same pattern 1000 (exactly one thousand) should be '1.0 thousand',
    # consistent with intword(1001) and intword(1000000).
    assert humanize.intword(1001) == "1.0 thousand"
    assert humanize.intword(1000) == "1.0 thousand"
    assert humanize.intword(-1000) == "-1.0 thousand"
