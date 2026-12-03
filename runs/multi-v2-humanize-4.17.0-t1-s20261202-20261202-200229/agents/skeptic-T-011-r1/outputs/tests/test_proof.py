import humanize


def test_activate_new_locale():
    # docstring: "Set `locale` as the current locale ... Search for locale in directory `path`."
    # Returns "Translation object for the selected locale."
    try:
        t = humanize.i18n.activate("fr_FR")
        assert t.gettext("second") != "" 
        assert humanize.naturaldelta(__import__("datetime").timedelta(days=3)) == "3 jours"
    finally:
        humanize.i18n.deactivate()
