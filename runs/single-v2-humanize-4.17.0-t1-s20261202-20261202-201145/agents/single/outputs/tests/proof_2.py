import humanize
def test_p():
    # naturalsize code comment/doc: 999999 bytes is 999.999 kB -> must step up to "1.0 MB"
    assert humanize.naturalsize(999999) == "1.0 MB"
