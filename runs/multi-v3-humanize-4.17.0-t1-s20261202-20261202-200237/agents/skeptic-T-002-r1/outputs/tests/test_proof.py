import humanize


def test_intword_below_thousand_unchanged():
    # docstring: >>> intword("100") -> '100'
    assert humanize.intword("100") == "100"
    assert humanize.intword(100) == "100"
