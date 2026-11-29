import humanize


def test_intword_1000_is_thousand():
    # Docstring: intword("12400") -> '12.4 thousand'; intword("1000000") -> '1.0 million'
    # (exact power boundary converts). By the same pattern 1000 -> '1.0 thousand',
    # and 1001 already gives '1.0 thousand'; only values < 1000 stay plain ("100" -> '100').
    assert humanize.intword(1001) == "1.0 thousand"
    assert humanize.intword(1000) == "1.0 thousand"
