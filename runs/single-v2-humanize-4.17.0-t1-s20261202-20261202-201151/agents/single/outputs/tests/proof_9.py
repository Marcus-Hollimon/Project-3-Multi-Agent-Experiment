import humanize
def test_x():
    # naturaltime docs: accepts int/float seconds
    assert humanize.naturaltime(30) == "30 seconds ago"
