import humanize


def test_metric_tiny_falls_back_to_scientific():
    # metric docstring: "For numbers that are either too huge or too tiny ...
    # it falls back to scientific()"
    assert humanize.metric(1e-40) == humanize.scientific(1e-40)


def test_metric_huge_falls_back_to_scientific():
    assert humanize.metric(1e40) == humanize.scientific(1e40)
