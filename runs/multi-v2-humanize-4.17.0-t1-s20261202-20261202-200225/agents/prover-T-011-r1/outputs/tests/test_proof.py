import humanize


def test_activate_new_locale_loads():
    # docstring: "Set `locale` as the current locale ... Raises: FileNotFoundError" only
    try:
        t = humanize.i18n.activate("fr_FR")
        assert t is not None
    finally:
        humanize.i18n.deactivate()
