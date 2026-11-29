"""Self-tests for benchmark/inject.py ("who checks the bug planter?").

Run:  .venv\\Scripts\\python.exe -m pytest benchmark/test_inject.py -q
Each operator is applied to a tiny known snippet and the result is checked exactly.
"""

from __future__ import annotations

import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inject  # noqa: E402

SNIPPET = '''\
def f(n, xs, flag=True):
    """Docstring with < and and inside: must never be mutated."""
    if n is None:
        return 0
    if n < 10 and flag:
        y = xs[1:]
        return n + 1
    total = n
    return total
'''


def _cands(src: str = SNIPPET):
    data = src.encode()
    finder = inject._Finder("m.py", data, random.Random(0))
    finder.visit(inject.ast.parse(data))
    return data, finder.out


def _mutate(op: str, contains: str) -> str:
    data, cands = _cands()
    picks = [c for c in cands if c.operator == op and contains in c.edit.original + c.description]
    assert picks, f"no {op} candidate matching {contains!r}"
    return inject.apply_edits(data, [picks[0].edit]).decode()


def test_comparison_boundary():
    assert "if n <= 10 and flag:" in _mutate("comparison_boundary", "<")


def test_bool_op_swap():
    assert "if n < 10 or flag:" in _mutate("bool_op_swap", "and")


def test_condition_negation():
    assert "if not (n is None):" in _mutate("condition_negation", "n is None")


def test_dropped_guard_removes_whole_if():
    out = _mutate("dropped_guard", "guard")
    assert "n is None" not in out and "return 0" not in out
    compile(out, "m.py", "exec")


def test_arith_off_by_one_in_arithmetic_and_slice():
    data, cands = _cands()
    outs = {inject.apply_edits(data, [c.edit]).decode() for c in cands if c.operator == "arith_off_by_one"}
    assert any("return n + 2" in o for o in outs)
    assert any("y = xs[2:]" in o for o in outs)


def test_wrong_constant_return_and_default():
    assert "return 1" in _mutate("wrong_constant", "0")
    assert "flag=False" in _mutate("wrong_constant", "True")


def test_return_swap_uses_other_local():
    out = _mutate("return_swap", "return total")
    last = out.rstrip().splitlines()[-1].strip()
    assert last.startswith("return ") and last != "return total"
    compile(out, "m.py", "exec")


def test_docstrings_never_mutated():
    data, cands = _cands()
    doc_end = SNIPPET.index('"""', SNIPPET.index('"""') + 3) + 3
    doc_start = SNIPPET.index('"""')
    for c in cands:
        assert not (doc_start <= c.edit.start < doc_end), c


def test_every_candidate_compiles():
    data, cands = _cands()
    for c in cands:
        compile(inject.apply_edits(data, [c.edit]), "m.py", "exec")


def test_deterministic_on_real_library():
    a = inject.find_candidates(inject.VENDOR, random.Random(7))
    b = inject.find_candidates(inject.VENDOR, random.Random(7))
    assert [(c.file, c.edit.start, c.edit.mutated) for c in a] == [
        (c.file, c.edit.start, c.edit.mutated) for c in b]


def test_apply_edits_refuses_stale_edit():
    data, cands = _cands()
    e = cands[0].edit
    bad = inject.Edit(e.file, e.start, e.end, "XYZ", e.mutated)
    try:
        inject.apply_edits(data, [bad])
    except AssertionError:
        return
    raise AssertionError("stale edit was applied")
