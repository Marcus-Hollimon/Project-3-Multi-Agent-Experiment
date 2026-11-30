import humanize
def test_intword_1000():
    # docstring: intword("12400") -> '12.4 thousand'; 1000 is one thousand, so '1.0 thousand'
    assert humanize.intword(1000) == "1.0 thousand"
