import humanize


def test_intword_1000_boundary():
    # Docstring: intword("1000000") -> '1.0 million' (exact power converts) and
    # intword("12400") -> '12.4 thousand'; thousand is a supported unit, so
    # exactly 1000 should be '1.0 thousand', as 1001 already is.
    assert humanize.intword(1001) == "1.0 thousand"
    assert humanize.intword(1000) == "1.0 thousand"
