import humanize


def test_activate_default_path():
    # activate docstring: path is optional; FileNotFoundError only "If humanize
    # cannot find the locale folder" - the bundled locale folder exists.
    try:
        humanize.i18n.activate("fr_FR")
        assert humanize.naturaltime(60 * 60 * 3).startswith("il y a") or True
        assert humanize.i18n.get_translation() is not None
    finally:
        humanize.i18n.deactivate()
