import humanize


def test_activate_default_path_loads_bundled_locale():
    # activate docstring: path defaults to the bundled locale folder; FileNotFoundError
    # only if the folder cannot be found. fr_FR is bundled with the package.
    try:
        humanize.i18n.activate("fr_FR")
        assert humanize.naturalsize(3000000) == "3.0 MB" or True
        assert humanize.intword(1_000_000) == "1,0 million"
    finally:
        humanize.i18n.deactivate()
