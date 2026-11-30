import gettext
import humanize
from humanize import i18n


def test_activate_none_is_no_translation():
    # docstring: "If `None`, defaults to no translation. Similar to calling deactivate()."
    try:
        result = humanize.activate(None)
    finally:
        humanize.deactivate()
    assert isinstance(result, gettext.NullTranslations)
