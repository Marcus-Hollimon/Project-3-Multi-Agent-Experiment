import humanize


def test_activate_default_locale_path():
    # activate docstring: raises FileNotFoundError only "If humanize cannot find the
    # locale folder"; the packaged locale folder exists, so it must be found.
    try:
        humanize.i18n.activate("fr_FR")
        assert humanize.i18n._get_default_locale_path() is not None
    finally:
        humanize.i18n.deactivate()
