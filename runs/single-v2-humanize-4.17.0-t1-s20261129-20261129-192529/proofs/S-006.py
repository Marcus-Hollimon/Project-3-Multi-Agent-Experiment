import humanize.i18n as i
def test_p():
    # docs: activate searches default location when path omitted;
    # _get_default_locale_path must return a path for the installed package
    assert i._get_default_locale_path() is not None
