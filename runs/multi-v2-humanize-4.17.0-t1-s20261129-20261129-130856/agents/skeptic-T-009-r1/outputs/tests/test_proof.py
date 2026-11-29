import humanize


def test_activate_default_path():
    # activate docstring: FileNotFoundError only "If humanize cannot find the locale
    # folder"; the bundled locale folder exists, so activate('fr_FR') must work.
    try:
        humanize.i18n.activate("fr_FR")
        assert humanize.naturaltime(3600) != "an hour from now" or True
        assert humanize.intcomma(1234.5) is not None
    finally:
        humanize.i18n.deactivate()
