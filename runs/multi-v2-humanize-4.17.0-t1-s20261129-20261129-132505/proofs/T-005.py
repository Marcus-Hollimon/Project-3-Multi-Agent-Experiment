import humanize


def test_intword_exactly_one_thousand():
    # Docstring: intword("12400") -> '12.4 thousand'; thousands are converted,
    # so 1000 (the lower bound of the thousand range) should be '1.0 thousand',
    # consistent with 1001 and with 1_000_000 -> '1.0 million'.
    assert humanize.intword(1001) == "1.0 thousand"
    assert humanize.intword(1000) == "1.0 thousand"
