import humanize


def test_metric_kilo():
    # docstring: >>> metric(1500, "V") -> '1.50 kV'
    assert humanize.metric(1500, "V") == "1.50 kV"
