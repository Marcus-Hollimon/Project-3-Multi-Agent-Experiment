import humanize


def test_intword_exact_thousand():
    # Docstring: intword("12400") -> '12.4 thousand'; 1_000_000 -> '1.0 million'
    # (exact power converts), so exactly 1000 should be '1.0 thousand',
    # consistent with intword(1001) == '1.0 thousand'.
    assert humanize.intword(1001) == "1.0 thousand"
    assert humanize.intword(1000) == "1.0 thousand"
