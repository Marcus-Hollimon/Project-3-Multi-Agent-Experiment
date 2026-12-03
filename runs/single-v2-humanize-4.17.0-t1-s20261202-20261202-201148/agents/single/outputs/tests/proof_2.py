import humanize
def test_round_up():
    # source comment/docs: 999999 bytes should read "1.0 MB", not "1000.0 kB"
    assert humanize.naturalsize(999999) == "1.0 MB"
