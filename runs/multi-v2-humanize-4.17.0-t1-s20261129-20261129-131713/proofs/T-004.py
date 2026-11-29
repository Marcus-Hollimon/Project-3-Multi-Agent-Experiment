import humanize


def test_intword_exactly_one_thousand():
    # Docstring: intword("1000000") -> '1.0 million'; "12400" -> '12.4 thousand'.
    # Values >= 1000 are scaled; 1000 is exactly one thousand, like 1000000 is one million.
    assert humanize.intword(1000) == "1.0 thousand"
