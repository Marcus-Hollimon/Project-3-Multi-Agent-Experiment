import humanize
def test_p():
    # naturaltime accepts "a number of seconds" (int/float)
    assert humanize.naturaltime(3) == "3 seconds ago"
