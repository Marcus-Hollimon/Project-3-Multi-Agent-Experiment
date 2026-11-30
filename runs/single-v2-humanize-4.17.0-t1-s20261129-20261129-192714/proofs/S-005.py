import humanize
def test_metric_fallback():
    # docstring: metric(1e40) -> '1.00 x 10⁴⁰' (falls back to scientific)
    assert humanize.metric(1e40) == "1.00 x 10⁴⁰"
