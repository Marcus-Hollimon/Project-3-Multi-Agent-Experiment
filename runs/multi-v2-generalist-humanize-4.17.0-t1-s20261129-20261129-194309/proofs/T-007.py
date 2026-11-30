import humanize
from humanize import i18n


def test_default_locale_path_found():
    # activate docstring: raises FileNotFoundError only "If humanize cannot find the locale folder";
    # the locale folder ships inside the package, so it must be found.
    try:
        assert i18n._get_default_locale_path() is not None
        humanize.activate("fr_FR")
    finally:
        humanize.deactivate()
