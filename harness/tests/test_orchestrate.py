"""Offline tests of the orchestrator: scripted fake agents, no LLM, no cost.

The fake agents act on the toy library from test_grade.py (clamp() and first() each have a
bug). The script exercises every path: a schema repair, duplicate candidates, a skeptic
rejection then approval, a proof the orchestrator catches passing on the buggy code, a
"cannot prove", the run budget cap, and finally grading the run's report.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import grade  # noqa: E402
import orchestrate  # noqa: E402
from test_grade import BOTH, BUG1, BUG2, ORIGINAL, _patch, _write_lib  # noqa: E402

FILE = "src/toylib/__init__.py"
GOOD = {"clamp": "from toylib import clamp\n\ndef test_hi():\n    assert clamp(5, 0, 1) == 1  # docstring: limit x to [lo, hi]\n",
        "first": "from toylib import first\n\ndef test_empty():\n    assert first([]) is None  # docstring: None if empty\n"}
PASSING = "from toylib import first\n\ndef test_one():\n    assert first([3]) == 3\n"


def cand(fn, line, **k):
    return {"file": FILE, "function": fn, "line": line, "description": f"{fn} misbehaves",
            "trigger_input": "x", "expected": "documented", "actual": "other",
            "contract_citation": "docstring", **k}


def fake_runner(role, prompt, workdir, agent_dir, **_):
    ws, name = Path(workdir), Path(agent_dir).name
    w = lambda rel, data: (ws / rel).parent.mkdir(parents=True, exist_ok=True) or (ws / rel).write_text(  # noqa: E731
        data if isinstance(data, str) else json.dumps(data), encoding="utf-8")
    if role == "cartographer":
        fns = [{"name": "clamp", "line": 1, "contract": "Limit x to [lo, hi]."},
               {"name": "first", "line": 10, "contract": "First item, or None if empty."}]
        if not name.endswith("-repair"):
            fns[0] = {"name": "clamp", "line": 1}          # missing "contract": schema error
        w("map.json", {"modules": [{"file": FILE, "functions": fns}]})
    elif role == "hunter":
        if "boundary" in name:
            w("candidates.json", {"candidates": [cand("clamp", 6)]})
        else:
            w("candidates.json", {"candidates": [cand("clamp", 6), cand("first", 12)]})
    elif role == "triager":
        allc = json.loads((ws / "all_candidates.json").read_text(encoding="utf-8"))["candidates"]
        clamp_ids = [c["id"] for c in allc if c["function"] == "clamp"]
        first_id = next(c["id"] for c in allc if c["function"] == "first")
        w("triaged.json", {"candidates": [
            {**cand("clamp", 6), "merged_from": clamp_ids, "rank": 1},
            {**cand("first", 12), "merged_from": [first_id], "rank": 2},
            {**cand("clamp", 3, description="imagined bug"), "merged_from": [], "rank": 3}],
            "dropped": []})
    elif role == "prover":
        c = json.loads((ws / "candidate.json").read_text(encoding="utf-8"))
        retry = (ws / "reviewer_feedback.txt").exists()
        if c["description"] == "imagined bug":
            w("proof.json", {"status": "cannot_prove", "claim": "could not reproduce"})
        else:
            test = PASSING if (c["function"] == "first" and not retry) else GOOD[c["function"]]
            w("tests/test_proof.py", test)
            w("proof.json", {"status": "proven", "claim": f"{c['function']} is wrong",
                             "test_file": "tests/test_proof.py"})
    elif role == "skeptic":
        c = json.loads((ws / "candidate.json").read_text(encoding="utf-8"))
        first_round = name.endswith("-r1")
        if c["function"] == "clamp" and first_round:
            w("verdict.json", {"verdict": "reject", "reason": "cite the docstring", "feedback": "add the citation"})
        else:
            w("verdict.json", {"verdict": "approve", "reason": "documented and fails for that reason"})
    Path(agent_dir).mkdir(parents=True, exist_ok=True)
    return {"result": "DONE", "usage": {"role": role, "cost_usd": 0.01, "input_tokens": 100,
                                        "output_tokens": 10}, "compactions": [], "raw": {}}


@pytest.fixture
def toy(tmp_path):
    work = _write_lib(tmp_path / "work", BOTH)
    (work / "docs").mkdir()
    (work / "README.md").write_text("toylib\n", encoding="utf-8")
    (work / "tests").mkdir()
    (work / "tests" / "README.md").write_text("proofs go here\n", encoding="utf-8")
    cfg = orchestrate.Config(benchmark="toy", work_dir=str(work), package_dir="src/toylib",
                             shards=[["__init__.py"]], specialists=["boundary", "logic"], workers=2)
    return tmp_path, cfg


def test_full_pipeline_then_grade(toy):
    tmp, cfg = toy
    run = orchestrate.Run(cfg, runner=fake_runner, run_id="t", runs_dir=tmp / "runs")
    status = run.execute()
    assert status["status"] == "complete" and not status["truncated"]
    rep = json.loads((run.dir / "report.json").read_text(encoding="utf-8"))
    states = {f["id"]: (f["function"], f["state"]) for f in rep["findings"]}
    assert states == {"T-001": ("clamp", "proven"), "T-002": ("first", "proven"),
                      "T-003": ("clamp", "unproven")}
    fnd = {f["id"]: f for f in json.loads((run.dir / "findings.json").read_text(encoding="utf-8"))["findings"]}
    # clamp: skeptic rejected round 1, approved round 2
    assert [r["skeptic"]["verdict"] for r in fnd["T-001"]["rounds"]] == ["reject", "approve"]
    # first: round 1 test PASSES on the buggy code -> the orchestrator rejects it, never reaches a skeptic
    r1 = fnd["T-002"]["rounds"][0]
    assert r1["orchestrator_check"] == "pass" and r1["skeptic"]["reason"].startswith("orchestrator")
    assert not (run.dir / "agents" / "skeptic-T-002-r1").exists()
    # the cartographer's first map.json was invalid -> exactly one repair call
    assert (run.dir / "agents" / "cartographer" / "schema_errors.json").exists()
    assert (run.dir / "agents" / "cartographer-repair").exists()
    # duplicates merged by the triager keep their hunter ids
    assert len(fnd["T-001"]["candidate"]["merged_from"]) == 2
    # tokens: one row per agent call, rolled up by stage
    u = json.loads((run.dir / "usage_summary.json").read_text(encoding="utf-8"))
    assert u["by_stage"]["hunt"]["agents"] == 2 and u["by_stage"]["map"]["agents"] == 2
    assert u["total"]["agents"] == len(list((run.dir / "agents").iterdir()))
    cfg_rec = json.loads((run.dir / "config.json").read_text(encoding="utf-8"))
    assert f"prover.{orchestrate.PROMPT_VERSION}.md" in cfg_rec["prompts"] and cfg_rec["work_tree_sha256"]
    # the workspaces were outside the repo and are cleaned up
    assert not run.base.exists() and orchestrate.ROOT not in run.base.parents

    # grade the run against the toy answer key: both bugs found
    original = _write_lib(tmp / "original", ORIGINAL)
    singles = {}
    for bid, code in (("BUG-1", BUG1), ("BUG-2", BUG2)):
        (tmp / f"{bid}.patch").write_text(_patch(code), encoding="utf-8", newline="\n")
        singles[bid] = tmp / f"{bid}.patch"
    bugs = [{"bug_id": "BUG-1", "file": FILE, "function": "clamp", "line": 6},
            {"bug_id": "BUG-2", "file": FILE, "function": "first", "line": 12}]
    g = grade.grade(rep, run.dir, grade.Benchmark("toy", original, Path(cfg.work_dir), singles, bugs))
    assert g["metrics"]["recall"] == 1.0 and g["metrics"]["precision"] == 1.0
    assert g["metrics"]["skeptic_agreement"] == 1.0


def test_budget_cap_truncates(toy):
    tmp, cfg = toy
    cfg.run_budget_usd = 0.025           # room for about 3 calls at $0.01
    run = orchestrate.Run(cfg, runner=fake_runner, run_id="b", runs_dir=tmp / "runs")
    status = run.execute()
    assert status["truncated"] is True
    u = json.loads((run.dir / "usage_summary.json").read_text(encoding="utf-8"))
    assert u["total"]["agents"] <= 4


def test_runs_are_append_only(toy):
    tmp, cfg = toy
    orchestrate.Run(cfg, runner=fake_runner, run_id="a", runs_dir=tmp / "runs").execute()
    with pytest.raises(SystemExit, match="append-only"):
        orchestrate.Run(cfg, runner=fake_runner, run_id="a", runs_dir=tmp / "runs")


def test_no_skeptic_ablation(toy):
    tmp, cfg = toy
    cfg.no_skeptic = True
    run = orchestrate.Run(cfg, runner=fake_runner, run_id="n", runs_dir=tmp / "runs")
    run.execute()
    assert not any(p.name.startswith("skeptic") for p in (run.dir / "agents").iterdir())
    rep = json.loads((run.dir / "report.json").read_text(encoding="utf-8"))
    assert [f["state"] for f in rep["findings"]] == ["proven", "proven", "unproven"]


def test_prompts_fill_without_leftover_placeholders():
    for role, fill in [("cartographer", {"modules": "m"}),
                       ("hunter", {"specialist": "S", "focus": "f", "bug_class": "b",
                                   "max_candidates": "8", "shard_files": "x"}),
                       ("triager", {"max_triaged": "20"}), ("prover", {"retry_block": ""}),
                       ("skeptic", {})]:
        for v in ("v1", "v2"):
            assert "{{" not in orchestrate.prompt_text(role, v, **fill)


def test_no_prover_ablation_reports_claims_and_scores_them_by_location(toy):
    import grade_claims
    tmp, cfg = toy
    cfg.no_prover = True
    run = orchestrate.Run(cfg, runner=fake_runner, run_id="np", runs_dir=tmp / "runs")
    run.execute()
    assert not any(p.name.startswith(("prover", "skeptic")) for p in (run.dir / "agents").iterdir())
    rep = json.loads((run.dir / "report.json").read_text(encoding="utf-8"))
    assert [f["state"] for f in rep["findings"]] == ["unproven"] * 3
    bugs = [{"bug_id": "BUG-1", "file": FILE, "function": "clamp", "line": 6},
            {"bug_id": "BUG-2", "file": FILE, "function": "first", "line": 12},
            {"bug_id": "BUG-3", "file": FILE, "function": "other", "line": 20}]
    src, claims = grade_claims.claims_of(run.dir)
    s = grade_claims.score(claims, bugs)
    assert src == "triaged.json" and s["claims"] == 3 and s["hits"] == 3   # imagined clamp bug still "hits"
    assert s["bugs_at_claimed_location"] == 2 and s["location_recall"] == round(2 / 3, 4)
    s = grade_claims.score([{"file": FILE, "function": "nowhere"}], bugs)
    assert s["false_alarms"] == 1 and s["claim_precision"] == 0.0


def test_generalist_ablation_one_hunter_per_shard_with_the_same_allowance(toy):
    tmp, cfg = toy
    cfg.specialists = ["generalist"]
    prompts = {}
    def runner(**k):
        prompts[Path(k["agent_dir"]).name] = k["prompt"]
        return fake_runner(**k)
    run = orchestrate.Run(cfg, runner=runner, run_id="g", runs_dir=tmp / "runs")
    run.execute()
    hunters = sorted(p.name for p in (run.dir / "agents").iterdir() if p.name.startswith("hunter"))
    assert hunters == ["hunter-generalist-s1"]
    prompt = prompts["hunter-generalist-s1"]
    assert f"up to {4 * cfg.max_candidates_per_hunter} candidates" in prompt
    assert all(t.lower() in prompt for t, _ in orchestrate.SPECIALISTS.values())


def test_v3_second_prover_retries_only_unproven_candidates(toy):
    """Iteration 2 (D-040): a fresh prover gets one more attempt at each candidate left unproven,
    sees why the first attempt failed, and still goes through the code check and the skeptic."""
    tmp, cfg = toy
    cfg.specialists, cfg.prove_attempts = ["generalist"], 2
    seen = {}
    def runner(**k):
        name, ws = Path(k["agent_dir"]).name, Path(k["workdir"])
        if k["role"] == "prover" and "-a2-" in name:
            if name.endswith("-r1"):     # only the first round of the second attempt gets the earlier outcome
                seen[name] = (ws / "previous_attempt.txt").read_text(encoding="utf-8")
                assert "previous_attempt.txt" in k["prompt"]
            c = json.loads((ws / "candidate.json").read_text(encoding="utf-8"))
            if c["description"] == "imagined bug":     # the second prover finds a real failing test
                (ws / "tests").mkdir(exist_ok=True)
                (ws / "tests" / "test_proof.py").write_text(GOOD["clamp"], encoding="utf-8")
                (ws / "proof.json").write_text(json.dumps({"status": "proven", "claim": "clamp is wrong",
                                                           "test_file": "tests/test_proof.py"}), encoding="utf-8")
                Path(k["agent_dir"]).mkdir(parents=True, exist_ok=True)
                return {"result": "DONE", "usage": {"role": "prover", "cost_usd": 0.01}, "compactions": [], "raw": {}}
        return fake_runner(**k)
    run = orchestrate.Run(cfg, runner=runner, run_id="v3", runs_dir=tmp / "runs")
    run.execute()
    agents = {p.name for p in (run.dir / "agents").iterdir()}
    # only the unproven candidate is retried; its second attempt goes through the skeptic loop as usual
    assert {n for n in agents if "-a2-" in n} == {"prover-T-003-a2-r1", "skeptic-T-003-a2-r1",
                                                  "prover-T-003-a2-r2", "skeptic-T-003-a2-r2"}
    assert seen["prover-T-003-a2-r1"].startswith("Outcome: unproven")
    rep = json.loads((run.dir / "report.json").read_text(encoding="utf-8"))
    assert [f["state"] for f in rep["findings"]] == ["proven", "proven", "proven"]
    fnd = json.loads((run.dir / "findings.json").read_text(encoding="utf-8"))["findings"]
    assert {"attempt": 2} in fnd[2]["rounds"]


def test_default_team_is_the_four_specialists_only():
    """D-041: the default hunter list must not pick up the generalist ablation's entry."""
    assert orchestrate.Config(benchmark="x").specialists == ["boundary", "logic", "errors", "state"]
