import humanize


def test_intword_below_thousand():
    # docstring: >>> intword("100") -> '100'
    assert humanize.intword("100") == "100"
    assert humanize.intword(999) == "999"
