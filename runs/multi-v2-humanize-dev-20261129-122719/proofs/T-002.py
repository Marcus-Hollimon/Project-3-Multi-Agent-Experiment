import humanize


def test_rounded_60_minutes_promoted_to_hour():
    # time.py comment: "59.9 minutes was rounded to 60 minutes, and thus it should
    # become 0 minutes and one hour more."
    assert humanize.precisedelta(3599.6, format="%0.0f") == "1 hour"
