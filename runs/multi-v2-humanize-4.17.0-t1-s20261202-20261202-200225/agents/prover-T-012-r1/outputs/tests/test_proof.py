import humanize


def test_naturaltime_accepts_number_of_seconds():
    # naturaltime docs: value may be "datetime, timedelta, int or float"; numbers are
    # seconds, past tense unless future is True. Helper must pass through other types.
    assert humanize.naturaltime(30, future=False) == "30 seconds ago"
