from humanize import metric
def test_x():
    # docstring: metric(1500, "V") -> "1.50 kV"
    assert metric(1500, "V") == "1.50 kV"
