import humanize


def test_metric_huge_falls_back_to_scientific():
    # docstring: metric(1e40) -> '1.00 x 10⁴⁰' (falls back to scientific())
    assert humanize.metric(1e40) == "1.00 x 10⁴⁰"


def test_metric_tiny_falls_back_to_scientific():
    # docstring: too tiny values fall back to scientific(); must not crash
    assert humanize.metric(1e-35) == humanize.scientific(1e-35, 2)
