import humanize
def test_naturaltime_seconds():
    # naturaltime docs: value may be "a number of seconds"
    assert humanize.naturaltime(3) == "3 seconds ago"
