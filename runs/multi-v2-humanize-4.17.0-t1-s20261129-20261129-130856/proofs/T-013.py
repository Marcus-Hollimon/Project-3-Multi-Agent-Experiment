import humanize


def test_intword_exactly_one_thousand():
    # Docstring: intword("12400") -> '12.4 thousand'; 1_000_000 -> "1.0 million"
    # (exact power boundary is converted), so 1000 should be '1.0 thousand'.
    assert humanize.intword(1000) == "1.0 thousand"


def test_intword_boundary_consistent():
    # 1001 is converted, 1000 must be too; same as 10**6 -> '1.0 million'.
    assert humanize.intword(1001) == "1.0 thousand"
    assert humanize.intword(1000) == humanize.intword(1001)
