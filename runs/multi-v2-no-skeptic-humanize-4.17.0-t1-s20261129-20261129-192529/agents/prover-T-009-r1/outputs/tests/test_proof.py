import humanize


def test_activate_none_is_no_translation():
    # docstring: "If None, defaults to no translation. Similar to calling deactivate()."
    try:
        t = humanize.activate(None)
    finally:
        humanize.deactivate()
    assert t is humanize.i18n._TRANSLATIONS[None]
