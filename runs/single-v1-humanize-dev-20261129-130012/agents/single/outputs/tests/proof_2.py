import datetime as dt
import humanize


def test_precisedelta_minutes_promote_to_hour():
    # Comment in code/docs: "59.9 minutes was rounded to 60 minutes, and thus it should become
    # 0 minutes and one hour more." Same promotion rule as seconds>=60 / hours>=24.
    d = dt.timedelta(minutes=59, seconds=40)
    assert humanize.precisedelta(d, minimum_unit="minutes", format="%.0f") == "1 hour"
