import humanize
def test_p():
    # docstring: >>> metric(1500, "V") -> '1.50 kV'
    assert humanize.metric(1500, "V") == "1.50 kV"
