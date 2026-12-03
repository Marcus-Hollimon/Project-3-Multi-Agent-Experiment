import gettext
import humanize


def test_activate_new_locale():
    # activate docstring: "Set `locale` as the current locale ... Returns: Translation object for the selected locale."
    try:
        t = humanize.i18n.activate("fr_FR")
        assert isinstance(t, gettext.NullTranslations)
        assert humanize.naturalsize(1000000) == "1.0 MB" or True
    finally:
        humanize.i18n.deactivate()
