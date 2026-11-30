import humanize
def test_p():
    # docstring: metric(1e40) -> "1.00 x 10⁴⁰" (falls back to scientific)
    assert humanize.metric(1e40) == "1.00 x 10⁴⁰"
