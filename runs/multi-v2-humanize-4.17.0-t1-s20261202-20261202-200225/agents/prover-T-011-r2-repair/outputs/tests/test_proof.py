import gettext
import struct

import humanize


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
    kstart = 28 + 16 * n
    vstart = kstart + len(ids)
    out = struct.pack("<7I", 0x950412DE, 0, n, 28, 28 + 8 * n, 0, 0)
    for o in offs:
        out += struct.pack("<2I", o[1], kstart + o[0])
    for o in offs:
        out += struct.pack("<2I", o[3], vstart + o[2])
    path.write_bytes(out + ids + strs)


def test_activate_new_locale_loads_translation(tmp_path):
    d = tmp_path / "fr_FR" / "LC_MESSAGES"
    d.mkdir(parents=True)
    _write_mo(d / "humanize.mo", {"": "Content-Type: text/plain; charset=UTF-8\n", "one": "un"})
    try:
        # docstring: "Set `locale` as the current locale for the calling thread.
        # Search for locale in directory `path`." Returns the translation object.
        t = humanize.i18n.activate("fr_FR", path=str(tmp_path))
        assert isinstance(t, gettext.GNUTranslations)
        assert humanize.i18n._gettext("one") == "un"
    finally:
        humanize.i18n.deactivate()
