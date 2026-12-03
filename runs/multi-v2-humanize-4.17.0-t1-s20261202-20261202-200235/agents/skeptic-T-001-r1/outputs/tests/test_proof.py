import humanize


def test_intword_small_value():
    # docstring: >>> intword("100") -> '100'
    assert humanize.intword("100") == "100"
    assert humanize.intword(999) == "999"
