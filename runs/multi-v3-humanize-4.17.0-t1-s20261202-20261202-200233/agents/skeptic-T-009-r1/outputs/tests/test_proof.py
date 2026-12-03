import gettext
import humanize


def test_activate_first_time_returns_translation():
    humanize.deactivate()
    humanize.i18n._TRANSLATIONS.pop("fr_FR", None)
    try:
        # docstring: "Returns: gettext.NullTranslations: Translation object for the selected locale."
        t = humanize.i18n.activate("fr_FR")
        assert isinstance(t, gettext.NullTranslations)
    finally:
        humanize.deactivate()
