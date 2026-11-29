import humanize


def test_minutes_rounding_carries_to_hour():
    # Code comment in precisedelta: "59.9 minutes was rounded to 60 minutes, and thus
    # it should become 0 minutes and one hour more."
    assert humanize.precisedelta(3599.9, minimum_unit="minutes", format="%0.0f") == "1 hour"
