import humanize
def test_p():
    # docs: naturaltime accepts a number of seconds
    assert humanize.naturaltime(5) == "5 seconds ago"
