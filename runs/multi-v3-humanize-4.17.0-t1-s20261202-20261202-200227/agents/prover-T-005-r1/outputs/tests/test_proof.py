import humanize


def test_metric_kilo():
    # docstring: metric(1500, "V") -> '1.50 kV'
    assert humanize.metric(1500, "V") == "1.50 kV"
    # docstring: metric(123_000) -> '123 k'
    assert humanize.metric(1000, "V") == "1.00 kV"
