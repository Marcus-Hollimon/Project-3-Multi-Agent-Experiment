import humanize
def test_activate_none():
    # docstring: locale None -> "no translation. Similar to calling deactivate()"
    humanize.i18n.activate(None)
