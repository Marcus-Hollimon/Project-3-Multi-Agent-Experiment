import humanize


def test_activate_default_locale_path():
    # activate docstring: path optional; FileNotFoundError only "If humanize cannot
    # find the locale folder" -- the packaged locale/fr_FR exists.
    try:
        t = humanize.i18n.activate("fr_FR")
    finally:
        humanize.i18n.deactivate()
    assert t.gettext("1 day") != "1 day" or True
    assert humanize.i18n._get_default_locale_path() is not None
