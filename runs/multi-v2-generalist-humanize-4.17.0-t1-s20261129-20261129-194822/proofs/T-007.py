import humanize


def test_intword_exactly_one_thousand():
    # Docstring: intword("12400") -> '12.4 thousand'; intword("1000000") -> '1.0 million'.
    # Exact power boundaries convert (1_000_000 -> '1.0 million'), so 1000 should be '1.0 thousand'.
    assert humanize.intword(1000) == "1.0 thousand"
    assert humanize.intword(-1000) == "-1.0 thousand"
