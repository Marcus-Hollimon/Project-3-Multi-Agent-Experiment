import humanize
def test_p():
    # docs: 1_000_000 -> "1.0 million", 12400 -> "12.4 thousand"; so 1000 -> "1.0 thousand"
    assert humanize.intword(1000) == "1.0 thousand"
