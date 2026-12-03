from humanize import naturalsize
def test_x():
    # code comment/docs: rounding up to 1000.0 kB must step to next suffix
    assert naturalsize(999999) == "1.0 MB"
