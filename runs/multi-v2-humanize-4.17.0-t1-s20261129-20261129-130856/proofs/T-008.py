import humanize


def test_activate_none_resets_translation():
    # docstring: "If `None`, defaults to no translation. Similar to calling deactivate()."
    humanize.i18n.deactivate()
    try:
        humanize.i18n.activate(None)  # must not raise
    finally:
        humanize.i18n.deactivate()
