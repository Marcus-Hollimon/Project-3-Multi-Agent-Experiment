import humanize
def test_p():
    # naturaltime docstring: accepts "a number of seconds"
    assert humanize.naturaltime(3) == "3 seconds ago"
