import humanize


def test_intword_exactly_one_thousand():
    # Docstring: intword("1000000") -> '1.0 million'; values >= the first power (1000)
    # are converted to words, same boundary as million. 1001 already gives '1.0 thousand'.
    assert humanize.intword(1000) == "1.0 thousand"


def test_intword_negative_one_thousand():
    assert humanize.intword(-1000) == "-1.0 thousand"
