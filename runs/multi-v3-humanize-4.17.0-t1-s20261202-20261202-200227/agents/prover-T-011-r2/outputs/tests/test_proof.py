import struct

import humanize
from humanize import i18n


def _write_mo(path, messages):
    keys = sorted(messages)
    ids = b""
    strs = b""
    offs = []
    for k in keys:
        kb, vb = k.encode(), messages[k].encode()
        offs.append((len(ids), len(kb), len(strs), len(vb)))
        ids += kb + b"\0"
        strs += vb + b"\0"
    n = len(keys)
    keystart = 7 * 4 + 16 * n
    valuestart = keystart + len(ids)
    out = struct.pack("Iiiiiii", 0x950412DE, 0, n, 28, 28 + 8 * n, 0, 0)
    for o in offs:
        out += struct.pack("ii", o[1], keystart + o[0])
    for o in offs:
        out += struct.pack("ii", o[3], valuestart + o[2])
    path.write_bytes(out + ids + strs)


def test_activate_new_locale_loads_translation(tmp_path):
    # activate docstring: "Set `locale` as the current locale ... Search for locale in
    # directory `path`." Returns: "Translation object for the selected locale."
    d = tmp_path / "fr_FR" / "LC_MESSAGES"
    d.mkdir(parents=True)
    _write_mo(d / "humanize.mo", {"": "Content-Type: text/plain; charset=UTF-8\n"})
    i18n._TRANSLATIONS.pop("fr_FR", None)
    try:
        t = i18n.activate("fr_FR", path=str(tmp_path))  # KeyError on buggy code
        assert t is i18n.get_translation()
        assert t is not i18n._TRANSLATIONS[None]
    finally:
        i18n.deactivate()
        i18n._TRANSLATIONS.pop("fr_FR", None)
