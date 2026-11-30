import humanize


def test_activate_none_is_no_translation():
    # docstring: "If None, defaults to no translation. Similar to calling deactivate()."
    try:
        t = humanize.activate(None)
        assert t.gettext("x") == "x"
        assert humanize.naturalsize(1000) == "1.0 kB"
    finally:
        humanize.deactivate()
