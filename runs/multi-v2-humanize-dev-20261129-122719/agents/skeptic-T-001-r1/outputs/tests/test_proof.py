import datetime as dt
import humanize


def test_naturaldelta_exactly_one_hour():
    # naturaldelta docstring: rounded to nearest sensible unit; 3601s -> "an hour",
    # so exactly one hour (3600s) must also be "an hour", not "0 years".
    assert humanize.naturaldelta(dt.timedelta(seconds=3600)) == "an hour"
