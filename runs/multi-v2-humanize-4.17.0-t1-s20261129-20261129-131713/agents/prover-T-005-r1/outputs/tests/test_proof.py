import humanize


def test_metric_huge_falls_back_to_scientific():
    # docstring: "too huge ... it falls back to scientific()": metric(1e40) -> '1.00 x 10⁴⁰'
    assert humanize.metric(1e40) == "1.00 x 10⁴⁰"
