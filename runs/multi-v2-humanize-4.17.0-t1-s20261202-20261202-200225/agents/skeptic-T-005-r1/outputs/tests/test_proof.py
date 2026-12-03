import humanize


def test_metric_kilo_prefix():
    # docstring: metric(1500, "V") -> '1.50 kV'
    assert humanize.metric(1500, "V") == "1.50 kV"


def test_metric_kilo_prefix_1000():
    # 1e3 is one kilo; docstring example metric(123_000) -> '123 k'
    assert humanize.metric(1000, "V") == "1.00 kV"
