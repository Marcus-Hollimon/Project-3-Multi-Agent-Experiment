import pathlib

from humanize import i18n


def test_default_locale_path_found():
    # activate() docstring: `path` is optional and FileNotFoundError is raised only
    # if humanize cannot find the locale folder; the package bundles a locale dir,
    # so the default path must resolve to it.
    p = i18n._get_default_locale_path()
    assert p is not None
    assert pathlib.Path(p).name == "locale"
