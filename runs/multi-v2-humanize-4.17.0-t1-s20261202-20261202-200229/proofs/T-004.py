import humanize

def test_metric_kilo():
    # docstring: metric(1500, "V") -> '1.50 kV'
    assert humanize.metric(1500, "V") == "1.50 kV"

def test_metric_kilo_no_unit():
    # docstring: metric(123_000) -> '123 k'; 1000 is the same kilo range
    assert humanize.metric(1000) == "1.00 k"
