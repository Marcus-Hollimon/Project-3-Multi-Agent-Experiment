import humanize


def test_intword_one_thousand():
    # docstring: intword("12400") -> '12.4 thousand'; thousands are expressed in words,
    # so 1000 is implied to be '1.0 thousand' (the 'thousand' unit starts at 10**3)
    assert humanize.intword(1000) == "1.0 thousand"
