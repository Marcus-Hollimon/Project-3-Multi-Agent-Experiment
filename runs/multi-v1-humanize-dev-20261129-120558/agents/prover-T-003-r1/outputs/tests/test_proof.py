import datetime as dt
import humanize


# src/humanize/time.py ~l.617: "Due to rounding, it could be that a unit is high enough to be
# promoted to a higher unit. Example: 59.9 minutes was rounded to 60 minutes, and thus it
# should become 0 minutes and one hour more."
def test_minutes_promoted_to_hour():
    assert humanize.precisedelta(3570, minimum_unit="minutes", format="%0.0f") == "1 hour"


def test_no_60_minutes_after_rounding():
    td = dt.timedelta(minutes=119, seconds=59.9)
    assert humanize.precisedelta(td, minimum_unit="minutes", format="%0.0f") == "2 hours"
