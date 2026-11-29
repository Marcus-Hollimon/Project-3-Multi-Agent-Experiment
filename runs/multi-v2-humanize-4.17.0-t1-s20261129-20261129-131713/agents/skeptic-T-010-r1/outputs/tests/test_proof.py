import humanize


def test_activate_default_path_finds_bundled_locale():
    # activate docstring: `path` is optional; FileNotFoundError only "If humanize
    # cannot find the locale folder" -- the bundled locale folder exists.
    try:
        humanize.i18n.activate("fr_FR")
    finally:
        humanize.i18n.deactivate()
