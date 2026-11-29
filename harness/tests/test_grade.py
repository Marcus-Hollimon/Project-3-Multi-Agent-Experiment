"""Fixture tests for the grader ("who validates the validator", spec 03).

A toy library with two known bugs; each proof below has a verdict we know in advance.
These need no sealed data, so they run anywhere (CI included).
"""

from __future__ import annotations

import difflib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import grade  # noqa: E402
import leakcheck  # noqa: E402

ORIGINAL = '''\
def clamp(x, lo, hi):
    """Limit x to the range [lo, hi]."""
    if x < lo:
        return lo
    if x > hi:
        return hi
    return x


def first(xs):
    """First item of xs, or None if xs is empty."""
    if not xs:
        return None
    return xs[0]
'''
BUG1 = ORIGINAL.replace("        return hi\n", "        return lo\n")                 # clamp: wrong return
BUG2 = ORIGINAL.replace("    if not xs:\n        return None\n", "")                 # first: dropped guard
BOTH = BUG1.replace("    if not xs:\n        return None\n", "")

PROOFS = {
    "TP1": "from toylib import clamp\ndef test_hi():\n    assert clamp(5, 0, 1) == 1\n",
    # the buggy library crashes (IndexError); the original passes, so it counts (D-024)
    "TP2": "from toylib import first\ndef test_empty():\n    assert first([]) is None\n",
    "FP": "from toylib import clamp\ndef test_wrong_claim():\n    assert clamp(0, 0, 1) == 1\n",
    "IMPORT": "from toylib import does_not_exist\ndef test_x():\n    assert does_not_exist() == 1\n",
    "PASSES": "from toylib import clamp\ndef test_mid():\n    assert clamp(0.5, 0, 1) == 0.5\n",
    "TYPO": "from toylib import clamp\ndef test_typo():\n    assert clamp(5, 0, 1) == undefined_name\n",
    "MULTI": ("from toylib import clamp, first\ndef test_both():\n"
              "    assert clamp(5, 0, 1) == 1 and first([]) is None\n"),
    "SKIP": "import pytest\n@pytest.mark.skip\ndef test_s():\n    assert False\n",
    "DUP1": "from toylib import clamp\ndef test_hi_again():\n    assert clamp(9, 0, 3) == 3\n",
    "PART_SKIP": ("import pytest\nfrom toylib import clamp\n@pytest.mark.skip\ndef test_s():\n    pass\n"
                  "def test_hi():\n    assert clamp(7, 0, 2) == 2\n"),
    "RAISES": ("import pytest\nfrom toylib import first\ndef test_r():\n"
               "    with pytest.raises(IndexError):\n        first([])\n"),
    # D-030: the ORIGINAL library also crashes, inside its own code (None < 0 -> TypeError):
    # a possible pre-existing bug, labelled separately and never credited
    "PREEXIST": "from toylib import clamp\ndef test_none():\n    assert clamp(None, 0, 1) is None\n",
}


def _write_lib(root: Path, code: str) -> Path:
    pkg = root / "src" / "toylib"
    pkg.mkdir(parents=True)
    (pkg / "__init__.py").write_text(code, encoding="utf-8", newline="\n")
    return root


def _patch(new: str) -> str:
    return "".join(difflib.unified_diff(ORIGINAL.splitlines(True), new.splitlines(True),
                                        fromfile="a/src/toylib/__init__.py",
                                        tofile="b/src/toylib/__init__.py"))


@pytest.fixture(scope="module")
def graded(tmp_path_factory):
    t = tmp_path_factory.mktemp("toy")
    original = _write_lib(t / "original", ORIGINAL)
    buggy = _write_lib(t / "buggy", BOTH)
    singles = {}
    for bid, code in (("BUG-1", BUG1), ("BUG-2", BUG2)):
        p = t / f"{bid}.patch"
        p.write_text(_patch(code), encoding="utf-8", newline="\n")
        singles[bid] = p
    bugs = [{"bug_id": "BUG-1", "source": "injected", "file": "src/toylib/__init__.py",
             "function": "clamp", "line": 6},
            {"bug_id": "BUG-2", "source": "historical",
             "functions": ["src/toylib/__init__.py::first"]}]
    bench = grade.Benchmark("toy", original, buggy, singles, bugs)

    run = t / "run"
    (run / "proofs").mkdir(parents=True)
    findings = []
    for fid, code in PROOFS.items():
        (run / "proofs" / f"{fid}.py").write_text(code, encoding="utf-8")
        fn = "first" if fid in ("TP2", "MULTI", "RAISES") else "clamp"
        findings.append({"id": fid, "state": "proven", "file": "src/toylib/__init__.py",
                         "function": fn, "line": 3, "test_file": f"proofs/{fid}.py",
                         "skeptic": "approve"})
    findings[0]["skeptic"] = "reject"              # TP1: skeptic wrongly rejects
    findings.append({"id": "GONE", "state": "proven", "file": "x.py", "function": "f",
                     "test_file": "proofs/missing.py", "skeptic": "approve"})
    findings.append({"id": "IDEA", "state": "unproven", "file": "x.py", "function": "g"})
    report = {"benchmark_id": "toy", "findings": findings}
    res = grade.grade(report, run, bench, sys.executable)
    return res, {g["id"]: g for g in res["findings"]}


@pytest.mark.parametrize("fid,verdict,bug", [
    ("TP1", "TRUE_POSITIVE", "BUG-1"),
    ("TP2", "TRUE_POSITIVE", "BUG-2"),
    ("DUP1", "TRUE_POSITIVE", "BUG-1"),
    ("RAISES", "INVALID_PROOF", None),         # asserts the buggy crash, so it PASSES on buggy code
    ("FP", "FALSE_POSITIVE", None),
    ("IMPORT", "INVALID_PROOF", None),
    ("PASSES", "INVALID_PROOF", None),
    ("TYPO", "INVALID_PROOF", None),
    ("PREEXIST", "INVALID_PROOF", None),
    ("SKIP", "INVALID_PROOF", None),
    ("GONE", "INVALID_PROOF", None),
    ("MULTI", "TRUE_POSITIVE_MULTI", "BUG-2"),
    ("PART_SKIP", "TRUE_POSITIVE", "BUG-1"),  # finding names first() -> credited to BUG-2
    ("IDEA", "NOT_TESTED", None),
])
def test_verdicts(graded, fid, verdict, bug):
    g = graded[1][fid]
    assert g["verdict"] == verdict, g
    assert g.get("bug_id") == bug


def test_invalid_reasons(graded):
    by = graded[1]
    assert by["IMPORT"]["buggy"] == "invalid:collect_error"
    assert by["TYPO"]["buggy"] == "fail:crash:NameError"      # crashes on the original too
    assert by["TYPO"]["reason"] == "broken_test"              # raised in the test file
    assert not by["TYPO"].get("possible_preexisting")
    assert by["PREEXIST"]["buggy"] == by["PREEXIST"]["original"] == "fail:crash:TypeError"
    assert by["PREEXIST"]["reason"] == "fails_on_original"     # raised inside the library
    assert by["PREEXIST"]["possible_preexisting"] is True
    assert by["SKIP"]["buggy"] == "invalid:no_tests"           # only test is skipped
    assert by["TP1"]["buggy"] == "fail:assertion"
    assert by["TP2"]["buggy"] == "fail:crash:IndexError"
    assert by["PART_SKIP"]["verdict"] == "TRUE_POSITIVE"        # a skipped sibling is ignored
    assert by["TP2"]["fails_on_bugs"] == ["BUG-2"]
    assert by["MULTI"]["fails_on_bugs"] == ["BUG-1", "BUG-2"]


def test_metrics(graded):
    m = graded[0]["metrics"]
    assert m["bugs_planted"] == 2 and m["bugs_found"] == 2 and m["recall"] == 1.0
    assert m["recall_by_source"]["injected"]["found"] == 1
    assert m["recall_by_source"]["historical"]["found"] == 1
    assert m["proven"] == 13
    assert m["true_positive_findings"] == 5 and m["duplicates"] == 3
    assert m["precision"] == round(5 / 13, 4)
    assert m["possible_preexisting"] == 1 and m["possible_preexisting_ids"] == ["PREEXIST"]
    assert m["precision_excl_preexisting"] == round(5 / 12, 4)  # D-031
    assert m["unproven"] == 1
    # skeptic approved 12 graded proofs (4 right) and rejected TP1 (wrong): 4/13 agree
    assert m["skeptic_judged"] == 13 and m["skeptic_agreement"] == round(4 / 13, 4)


def test_control_run(tmp_path):
    lib = _write_lib(tmp_path / "lib", ORIGINAL)
    bench = grade.Benchmark("toy-control", lib, lib, {}, [], control=True)
    run = tmp_path / "run"
    (run / "proofs").mkdir(parents=True)
    (run / "proofs" / "a.py").write_text(PROOFS["FP"], encoding="utf-8")
    (run / "proofs" / "b.py").write_text(PROOFS["PASSES"], encoding="utf-8")
    report = {"findings": [{"id": "A", "state": "proven", "test_file": "proofs/a.py"},
                           {"id": "B", "state": "proven", "test_file": "proofs/b.py"}]}
    res = grade.grade(report, run, bench, sys.executable)
    assert [g["verdict"] for g in res["findings"]] == ["CONTROL_ALARM", "INVALID_PROOF"]
    assert res["metrics"]["control_alarms"] == 1 and res["metrics"]["recall"] is None


def test_hanging_proof_does_not_sink_the_others(tmp_path, monkeypatch):
    monkeypatch.setattr(grade, "RUN_TIMEOUT_S", 20)
    monkeypatch.setattr(grade, "SINGLE_TIMEOUT_S", 8)
    lib = _write_lib(tmp_path / "lib", BUG1)
    proofs = {}
    for fid, code in (("HANG", "def test_h():\n    while True:\n        pass\n"), ("TP1", PROOFS["TP1"])):
        p = tmp_path / f"{fid}.py"
        p.write_text(code, encoding="utf-8")
        proofs[fid] = p
    st = grade.run_proofs(lib, proofs, sys.executable, tmp_path / "scratch")
    assert st == {"HANG": "invalid:timeout", "TP1": "fail:assertion"}


def test_file_status_rules():
    def call(o, **k):
        return {"when": "call", "outcome": o, **k}
    assert grade.file_status([]) == "invalid:no_tests"
    assert grade.file_status([call("passed"), call("passed")]) == "pass"
    assert grade.file_status([call("passed"), call("failed", kind="assertion")]) == "fail:assertion"
    assert grade.file_status([call("failed", kind="crash", exc_type="KeyError")]) == "fail:crash:KeyError"
    assert grade.file_status([call("failed", kind="crash", exc_type="KeyError"),
                              call("failed", kind="assertion")]) == "fail:assertion"
    assert grade.file_status([call("skipped"), call("passed")]) == "pass"
    assert grade.file_status([{"when": "setup", "outcome": "skipped"}]) == "invalid:no_tests"
    assert grade.file_status([{"when": "setup", "outcome": "failed"}, call("passed")]
                             ) == "invalid:setup_failed"


def test_cli_refuses_to_overwrite_a_grade(tmp_path, monkeypatch):
    (tmp_path / "grade.json").write_text("{}", encoding="utf-8")
    (tmp_path / "report.json").write_text(json.dumps({"benchmark_id": "x", "findings": []}),
                                          encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["grade.py", "--run-dir", str(tmp_path)])
    with pytest.raises(SystemExit, match="append-only"):
        grade.main()


# ---------------------------------------------------------------------------- leak check
def test_leakcheck_catches_renamed_copy(tmp_path):
    hidden = tmp_path / "sealed"
    (hidden / "b").mkdir(parents=True)
    (hidden / "b" / "manifest.json").write_text('{"bugs": [1]}', encoding="utf-8")
    (hidden / "b" / "INJ-001.patch").write_text("--- a\n+++ b\n", encoding="utf-8")
    ws = tmp_path / "ws"
    ws.mkdir()
    (ws / "ok.py").write_text("x = 1\n", encoding="utf-8")
    (ws / "empty.py").write_text("", encoding="utf-8")
    assert leakcheck.check_workspace(ws, [hidden]) == []
    (ws / "notes.txt").write_bytes((hidden / "b" / "INJ-001.patch").read_bytes())
    (ws / "sub").mkdir()
    (ws / "sub" / "manifest.json").write_text("{}", encoding="utf-8")
    probs = leakcheck.check_workspace(ws, [hidden])
    assert len(probs) == 2 and any("notes.txt" in p for p in probs)


BUILT = sorted((grade.ROOT / "benchmark" / "build").glob("*/work"))


@pytest.mark.skipif(not BUILT, reason="no local benchmark builds (they are git-ignored until the reveal)")
@pytest.mark.parametrize("work", BUILT, ids=[w.parent.name for w in BUILT])
def test_real_agent_workspaces_have_no_leaks(work):
    assert leakcheck.check_workspace(work) == []
