import humanize
def test_p():
    # docstring: naturalsize(3000000) -> "3.0 MB"
    assert humanize.naturalsize(3000000) == "3.0 MB"
    # docstring: naturalsize(3000, True) -> "2.9 KiB"
    assert humanize.naturalsize(3000, True) == "2.9 KiB"
