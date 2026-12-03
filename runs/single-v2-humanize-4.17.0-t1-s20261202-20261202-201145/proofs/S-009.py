import humanize
def test_p():
    # naturaldelta: one hour (3600 s) should read "an hour" (3599 and 3601 both do)
    assert humanize.naturaldelta(3600) == "an hour"
