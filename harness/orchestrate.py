"""Orchestrator for the multi-agent bug hunt (spec 01). Plain Python, no LLM.

    python harness/orchestrate.py --benchmark humanize-dev                # full pipeline
    python harness/orchestrate.py --benchmark humanize-dev --grade        # ... then run the grader
    python harness/orchestrate.py --benchmark humanize-dev --no-skeptic   # ablation
    python harness/orchestrate.py --benchmark humanize-dev --v3           # iteration 2 (D-040)

Stages: MAP (cartographer) -> HUNT (specialists x shards, parallel) -> TRIAGE ->
PROVE <-> CHECK per candidate (parallel; prover and skeptic, at most `skeptic_rounds`
rejections) -> REPORT (assembled by this script from the facts, not by an LLM; D-026).

Guarantees a skeptic can check in the run record:
  - every agent works in its own fresh copy of the buggy code OUTSIDE the repo, and that copy is
    leak-checked (harness/leakcheck.py) before the agent starts; the sandbox hook keeps it there,
  - an agent's output must match its JSON schema (agents/schemas/); one repair attempt is allowed,
  - a proof is only sent to the skeptic after THIS script re-ran it on a fresh copy of the buggy
    code and saw it fail; otherwise it goes back to the prover as a rejection,
  - per-agent usage.json, tool_log.jsonl and NOTES.md, and per-stage token totals,
  - a run cost cap: once reached, no new agent starts and the run is marked truncated.
Output: runs/<run_id>/ with config.json, agents/, proofs/, findings.json, report.json (the
grader's input), report.md, usage_summary.json, status.json.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Callable

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(1, str(Path(__file__).resolve().parent.parent / "benchmark"))
import grade  # noqa: E402
import seal  # noqa: E402
import leakcheck  # noqa: E402
import schema  # noqa: E402
from agent_runner import DEFAULT_EFFORT, DEFAULT_MODEL, ROOT, run_agent  # noqa: E402

AGENTS = ROOT / "agents"
GIT = grade.GIT

SPECIALISTS = {
    "boundary": ("Boundary", "off-by-one errors, < vs <=, empty inputs, slicing, ranges, and the "
                 "thresholds where output switches unit, wording or format."),
    "logic": ("Logic", "wrong operator, swapped and/or, inverted conditions, wrong variable or "
              "branch used."),
    "errors": ("Errors & None", "missing None/empty/invalid-input handling, wrong exception type, "
               "swallowed errors, crashes on inputs the docs allow."),
    "state": ("State & data", "wrong return value, wrong default or constant, wrong rounding or "
              "precision, mutated inputs, aliasing."),
}
# Ablation `generalist` (spec 04): one hunter per shard covering all four specialties, with the
# same total candidate allowance per shard as the four specialists together.
SPECIALISTS["generalist"] = ("Generalist", "every kind of bug: " + " Also ".join(
    f"{t.lower()}: {f}" for t, f in (v for k, v in SPECIALISTS.items())))
DEFAULT_SHARDS = [["number.py", "filesize.py", "lists.py"], ["time.py", "i18n.py"]]
# The team's hunters per shard, as spec 01 describes them. Named explicitly (D-041): this default used to be
# list(SPECIALISTS), which silently gained the "generalist" entry above when the ablation was added, so most
# recorded multi-v2 runs had 4 specialists + 1 generalist per shard. Each run's config.json records its list.
TEAM_SPECIALISTS = ["boundary", "logic", "errors", "state"]
PROMPT_VERSION = "v2"   # v1 -> v2: specs/ITERATIONS.md, iteration 1
# Iteration 2 (D-040): system multi-v3 = the v2 prompts with two orchestration changes taken from the
# tier-1 evidence: one generalist hunter per shard (no overlapping hunters) and a second, independent
# prover for every candidate the first proving attempt did not prove.
SECOND_ATTEMPT_BLOCK = (
    "- `previous_attempt.txt` — an earlier, independent prover worked on this candidate and did not get a "
    "proof accepted; the file says why, and `previous_attempt_test.py` (if present) is its last test. Do "
    "not repeat that approach: try a different input, a different documented example, or a closer reading "
    "of the docs. If the docs really do not support the claim, report `cannot_prove`.\n")


@dataclass
class Config:
    benchmark: str
    system: str = f"multi-{PROMPT_VERSION}"
    prompt_version: str = PROMPT_VERSION
    model: str = DEFAULT_MODEL
    effort: str = DEFAULT_EFFORT
    shards: list[list[str]] = field(default_factory=lambda: [list(s) for s in DEFAULT_SHARDS])
    specialists: list[str] = field(default_factory=lambda: list(TEAM_SPECIALISTS))
    max_candidates_per_hunter: int = 8
    max_triaged: int = 20
    skeptic_rounds: int = 2
    no_skeptic: bool = False
    no_prover: bool = False              # ablation: triaged candidates reported without proof
    prove_attempts: int = 1              # v3: 2 = a fresh prover retries every candidate left unproven
    workers: int = 4
    agent_budget_usd: float = 3.0
    run_budget_usd: float = 40.0
    agent_timeout_s: int = 3600
    package_dir: str = "src/humanize"
    work_dir: str | None = None          # default: benchmark/build/<benchmark>/work
    note: str = ""


# ---------------------------------------------------------------------------- helpers
def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def prompt_text(role: str, version: str, **fill: str) -> str:
    text = (AGENTS / f"{role}.{version}.md").read_text(encoding="utf-8")
    for k, v in fill.items():
        text = text.replace("{{" + k + "}}", v)
    if "{{" in text:
        raise ValueError(f"unfilled placeholder in {role}.{version}.md")
    return text


def git_commit() -> str:
    r = subprocess.run([GIT, "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    # Run output under runs/ is data, not code: other runs' files there must not mark the code dirty.
    dirty = subprocess.run([GIT, "status", "--porcelain", "--", ".", ":(exclude)runs"], cwd=ROOT,
                           capture_output=True, text=True).stdout
    return r.stdout.strip() + ("+dirty" if dirty.strip() else "")


def seal_for(bench: str) -> dict:
    return seal.parse(seal.SEAL_FILE.read_text(encoding="utf-8")).get(bench, {})


def write_json(p: Path, data) -> None:
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, indent=2), encoding="utf-8", newline="\n")


# ---------------------------------------------------------------------------- the run
class Run:
    def __init__(self, cfg: Config, runner: Callable = run_agent, run_id: str | None = None,
                 runs_dir: Path | None = None):
        self.cfg, self.runner = cfg, runner
        self.work = Path(cfg.work_dir) if cfg.work_dir else ROOT / "benchmark" / "build" / cfg.benchmark / "work"
        if not (self.work / cfg.package_dir).is_dir():
            raise SystemExit(f"no built benchmark at {self.work}")
        self.run_id = run_id or f"{cfg.system}-{cfg.benchmark}-{time.strftime('%Y%m%d-%H%M%S')}"
        self.dir = (runs_dir or ROOT / "runs") / self.run_id
        if self.dir.exists():
            raise SystemExit(f"{self.dir} exists; runs are append-only")
        self.base = Path(tempfile.mkdtemp(prefix=f"bughunt_{self.run_id[:40]}_"))
        self.usage: list[dict] = []
        self.lock = threading.Lock()
        self.truncated = False
        self.events: list[dict] = []

    # ---- spending
    def spent(self) -> float:
        return sum(u.get("cost_usd") or 0 for u in self.usage)

    def log(self, **e) -> None:
        with self.lock:
            self.events.append({"time": time.strftime("%H:%M:%S"), **e})
        print(f"[{self.run_id[-15:]}] " + " ".join(f"{k}={v}" for k, v in e.items()), flush=True)

    # ---- one agent call in a fresh workspace
    def workspace(self, agent_id: str, inputs: dict[str, object]) -> Path:
        ws = self.base / agent_id
        shutil.copytree(self.work, ws, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for name, content in inputs.items():
            p = ws / name
            p.parent.mkdir(parents=True, exist_ok=True)
            if isinstance(content, Path):
                shutil.copy2(content, p)
            else:
                p.write_text(content if isinstance(content, str) else json.dumps(content, indent=2),
                             encoding="utf-8")
        leaks = leakcheck.check_workspace(ws)
        if leaks:
            raise RuntimeError(f"LEAK in {agent_id} workspace: {leaks}")
        return ws

    def call(self, stage: str, role: str, agent_id: str, prompt: str, ws: Path,
             out_file: str, schema_name: str) -> dict | None:
        """Run the agent, validate its output file, allow one repair attempt."""
        data = None
        for attempt in (1, 2):
            with self.lock:
                if self.spent() >= self.cfg.run_budget_usd:
                    self.truncated = True
            if self.truncated:
                self.log(stage=stage, agent=agent_id, skipped="run budget reached")
                return None
            rec = self.dir / "agents" / (agent_id if attempt == 1 else f"{agent_id}-repair")
            r = self.runner(role=role, prompt=prompt, workdir=ws, agent_dir=rec, model=self.cfg.model,
                            effort=self.cfg.effort, max_budget_usd=self.cfg.agent_budget_usd,
                            timeout_s=self.cfg.agent_timeout_s)
            u = {**r["usage"], "stage": stage, "agent_id": rec.name}
            with self.lock:
                self.usage.append(u)
            data, errs = schema.read_valid(ws / out_file, schema_name)
            self.save_outputs(ws, rec, out_file)
            self.log(stage=stage, agent=rec.name, ok=not errs, cost=u.get("cost_usd"))
            if not errs:
                return data
            write_json(rec / "schema_errors.json", errs)
            prompt = (f"Your output file {out_file} in this directory failed validation:\n"
                      + "\n".join(f"- {e}" for e in errs[:20])
                      + f"\nFix {out_file} so it matches the format in your instructions below, "
                        "then reply DONE.\n\n" + prompt)
        return None

    def save_outputs(self, ws: Path, rec: Path, out_file: str) -> None:
        out = rec / "outputs"
        for rel in [out_file, "tests/test_proof.py"]:
            if (ws / rel).is_file():
                (out / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ws / rel, out / rel)

    # ---- stages
    def stage_map(self) -> dict:
        modules = sorted({m for shard in self.cfg.shards for m in shard})
        ws = self.workspace("cartographer", {})
        prompt = prompt_text("cartographer", self.cfg.prompt_version,
                             modules=", ".join(f"`{self.cfg.package_dir}/{m}`" for m in modules))
        data = self.call("map", "cartographer", "cartographer", prompt, ws, "map.json", "map")
        if data is None:
            raise RuntimeError("cartographer produced no valid map.json")
        write_json(self.dir / "map.json", data)
        return data

    def stage_hunt(self, cmap: dict) -> list[dict]:
        jobs = [(si, spec) for si in range(len(self.cfg.shards)) for spec in self.cfg.specialists]

        def hunt(job):
            si, spec = job
            shard = self.cfg.shards[si]
            sub = {"modules": [m for m in cmap["modules"] if Path(m["file"]).name in shard]}
            title, focus = SPECIALISTS[spec]
            agent_id = f"hunter-{spec}-s{si + 1}"
            ws = self.workspace(agent_id, {"map.json": sub})
            cap = self.cfg.max_candidates_per_hunter * (4 if spec == "generalist" else 1)
            prompt = prompt_text("hunter", self.cfg.prompt_version, specialist=title, focus=focus,
                                 bug_class=spec, max_candidates=str(cap),
                                 shard_files=", ".join(f"`{self.cfg.package_dir}/{m}`" for m in shard))
            data = self.call("hunt", "hunter", agent_id, prompt, ws, "candidates.json", "candidates")
            return [{**c, "hunter": agent_id} for c in (data or {}).get("candidates", [])]

        with ThreadPoolExecutor(self.cfg.workers) as ex:
            results = list(ex.map(hunt, jobs))
        cands = [c for r in results for c in r]
        for i, c in enumerate(cands, 1):
            c["id"] = f"H-{i:03d}"
        write_json(self.dir / "candidates.json", {"candidates": cands})
        return cands

    def stage_triage(self, cmap: dict, cands: list[dict]) -> list[dict]:
        if not cands:
            write_json(self.dir / "triaged.json", {"candidates": [], "dropped": []})
            return []
        ws = self.workspace("triager", {"map.json": cmap, "all_candidates.json": {"candidates": cands}})
        prompt = prompt_text("triager", self.cfg.prompt_version, max_triaged=str(self.cfg.max_triaged))
        data = self.call("triage", "triager", "triager", prompt, ws, "triaged.json", "triaged")
        if data is None:      # fall back to the raw list, in order, so the run can continue
            data = {"candidates": cands, "dropped": [], "fallback": "triager failed; raw candidates used"}
        kept = sorted(data["candidates"], key=lambda c: c.get("rank", 10**6))[: self.cfg.max_triaged]
        for i, c in enumerate(kept, 1):
            c.setdefault("merged_from", [c["id"]] if "id" in c else [])
            c["id"] = f"T-{i:03d}"
        write_json(self.dir / "triaged.json", {**data, "candidates": kept})
        return kept

    def check_fails(self, test: Path, scratch: Path) -> tuple[str, str]:
        """Re-run a proof on a FRESH copy of the buggy code: (grader status, pytest output)."""
        v = grade.copy_src(self.work, scratch / "code")
        status = grade.run_proofs(v, {"p": test}, grade.DEFAULT_PYTHON, scratch / "run")["p"]
        tdir = scratch / "plain" / "tests"
        tdir.mkdir(parents=True)
        shutil.copy2(test, tdir / "test_proof.py")
        env = {k: val for k, val in os.environ.items() if not k.startswith(("PYTEST", "PYTHON"))}
        env.update(PYTHONPATH=str(v / "src"), PYTHONDONTWRITEBYTECODE="1")
        try:
            p = subprocess.run([grade.DEFAULT_PYTHON, "-m", "pytest", "-q", "-p", "no:cacheprovider",
                                "--tb=short", "tests/test_proof.py"], cwd=tdir.parent, env=env,
                               capture_output=True, text=True, timeout=120)
            output = (p.stdout + p.stderr)[-6000:]
        except subprocess.TimeoutExpired:
            output = "pytest timed out after 120 s"
        shutil.rmtree(scratch, ignore_errors=True)
        return status, output

    def prove_one(self, cand: dict, cmap: dict, attempt: int = 1, prior: dict | None = None) -> dict:
        tid, history = cand["id"], []
        feedback, prev_test = None, None
        tag = "" if attempt == 1 else f"-a{attempt}"
        for rnd in range(1, self.cfg.skeptic_rounds + 2):
            inputs: dict[str, object] = {"candidate.json": cand, "map.json": cmap}
            retry = ""
            if prior is not None and rnd == 1:      # fresh prover, told only why the earlier attempt failed
                inputs["previous_attempt.txt"] = f"Outcome: {prior['state']}. Reason: {prior.get('reason')}\n"
                if prior.get("test") and Path(prior["test"]).is_file():
                    inputs["previous_attempt_test.py"] = Path(prior["test"])
                retry = SECOND_ATTEMPT_BLOCK
            if feedback:
                inputs["previous_test_proof.py"] = prev_test
                inputs["reviewer_feedback.txt"] = feedback
                retry = ("- `previous_test_proof.py` — your previous attempt, and `reviewer_feedback.txt` — "
                         "why it was rejected. Address the feedback; write a fresh `tests/test_proof.py`.\n")
            pid = f"prover-{tid}{tag}-r{rnd}"
            ws = self.workspace(pid, inputs)
            prompt = prompt_text("prover", self.cfg.prompt_version, retry_block=retry)
            proof = self.call("prove", "prover", pid, prompt, ws, "proof.json", "proof")
            test = ws / "tests" / "test_proof.py"
            step = {"round": rnd, "prover": pid, "proof": proof}
            history.append(step)
            if proof is None or proof["status"] != "proven" or not test.is_file():
                return {"state": "unproven", "reason": "prover could not prove it" if proof else
                        "prover produced no valid proof.json", "history": history}
            status, output = self.check_fails(test, self.base / f"check-{pid}")
            step["orchestrator_check"] = status
            kept_test = self.dir / "agents" / pid / "outputs" / "tests" / "test_proof.py"
            if not grade.fails(status):
                feedback = (f"The harness re-ran your test on a fresh copy of the code and it did not "
                            f"fail validly (status: {status}). Output:\n{output}")
                prev_test, verdict = kept_test, {"verdict": "reject", "reason": f"orchestrator: {status}",
                                                 "feedback": feedback}
                step["skeptic"] = verdict
                if rnd > self.cfg.skeptic_rounds:
                    return {"state": "unproven", "reason": f"test does not fail ({status})", "history": history}
                continue
            if self.cfg.no_skeptic:
                return {"state": "proven", "test": kept_test, "skeptic": "approve", "history": history}
            sid = f"skeptic-{tid}{tag}-r{rnd}"
            sws = self.workspace(sid, {"candidate.json": cand, "map.json": cmap, "proof.json": proof,
                                       "tests/test_proof.py": test, "failure_output.txt": output})
            verdict = self.call("check", "skeptic", sid, prompt_text("skeptic", self.cfg.prompt_version),
                                sws, "verdict.json", "verdict")
            step["skeptic"] = verdict
            if verdict is None:
                return {"state": "rejected", "reason": "skeptic produced no valid verdict",
                        "test": kept_test, "skeptic": "reject", "history": history}
            if verdict["verdict"] == "approve":
                return {"state": "proven", "test": kept_test, "skeptic": "approve", "history": history}
            if rnd > self.cfg.skeptic_rounds:
                return {"state": "rejected", "reason": verdict["reason"], "test": kept_test,
                        "skeptic": "reject", "history": history}
            feedback, prev_test = verdict.get("feedback") or verdict["reason"], kept_test
        return {"state": "unproven", "reason": "rounds exhausted", "history": history}

    def stage_prove(self, cands: list[dict], cmap: dict) -> list[dict]:
        if self.cfg.no_prover:     # classic AI reviewer: claims only, scored by harness/grade_claims.py
            return [{"candidate": c, "state": "unproven", "history": [],
                     "reason": "no-prover ablation: reported without a proof"} for c in cands]
        def job(c):
            try:
                o = self.prove_one(c, cmap)
                for attempt in range(2, self.cfg.prove_attempts + 1):
                    if o["state"] == "proven" or self.truncated:
                        break
                    o2 = self.prove_one(c, cmap, attempt=attempt, prior=o)
                    o2["history"] = o["history"] + [{"attempt": attempt}] + o2["history"]
                    o2["attempts"] = attempt
                    if o2["state"] != "proven" and o.get("test") and not o2.get("test"):
                        o2["test"], o2["skeptic"] = o["test"], o.get("skeptic")   # keep the earlier test
                    o = o2
                return o
            except Exception as e:  # one broken candidate must not sink the run
                return {"state": "unproven", "reason": f"harness error: {e!r}", "history": []}
        with ThreadPoolExecutor(self.cfg.workers) as ex:
            outcomes = list(ex.map(job, cands))
        return [{"candidate": c, **o} for c, o in zip(cands, outcomes)]

    # ---- report (deterministic, D-026)
    def stage_report(self, results: list[dict]) -> dict:
        findings, report = [], []
        for r in results:
            c = r["candidate"]
            f = {"id": c["id"], "state": r["state"], "file": c["file"], "function": c["function"],
                 "line": c.get("line"), "description": c["description"]}
            if r.get("test") and Path(r["test"]).is_file():
                dest = self.dir / "proofs" / f"{c['id']}.py"
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(r["test"], dest)
                f["test_file"] = f"proofs/{c['id']}.py"
            if r.get("skeptic"):
                f["skeptic"] = r["skeptic"]
            report.append(f)
            findings.append({**f, "reason": r.get("reason"), "candidate": c,
                             "rounds": json.loads(json.dumps(r["history"], default=str))})
        out = {"benchmark_id": self.cfg.benchmark, "run_id": self.run_id, "findings": report}
        write_json(self.dir / "report.json", out)
        write_json(self.dir / "findings.json", {"findings": findings})
        lines = [f"# Bug report: {self.run_id}", ""]
        for state in ("proven", "rejected", "unproven"):
            group = [f for f in findings if f["state"] == state]
            lines += [f"## {state.capitalize()} ({len(group)})", ""]
            for f in group:
                lines.append(f"- **{f['id']}** `{f['file']}` `{f['function']}`: {f['description']}"
                             + (f" (test: `{f['test_file']}`)" if f.get("test_file") else "")
                             + (f" ({f['reason']})" if f.get("reason") and state != "proven" else ""))
            lines.append("")
        (self.dir / "report.md").write_text("\n".join(lines), encoding="utf-8")
        return out

    def usage_summary(self) -> dict:
        keys = ["input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens",
                "cost_usd", "wall_seconds", "compactions"]

        def total(rows):
            return {k: round(sum((u.get(k) or 0) for u in rows), 4) for k in keys} | {"agents": len(rows)}
        by = lambda key: {v: total([u for u in self.usage if u.get(key) == v])  # noqa: E731
                          for v in sorted({u.get(key) for u in self.usage})}
        return {"total": total(self.usage), "by_stage": by("stage"), "by_role": by("role"),
                "agents": self.usage}

    # ---- main
    def prompt_files(self) -> list[Path]:
        roles = ("cartographer", "hunter", "triager", "prover", "skeptic")
        return sorted(p for r in roles for p in AGENTS.glob(f"{r}.{self.cfg.prompt_version}.md"))

    def execute(self) -> dict:
        self.dir.mkdir(parents=True)
        cfg = asdict(self.cfg)
        write_json(self.dir / "config.json", {
            **cfg, "run_id": self.run_id, "started": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "git_commit": git_commit(), "seal": seal_for(self.cfg.benchmark),
            "work_tree_sha256": seal.tree_hash(self.work),
            "prompts": {p.name: sha256(p) for p in self.prompt_files()},
            "schemas": {p.name: sha256(p) for p in sorted((AGENTS / "schemas").glob("*.json"))},
        })
        status = {"status": "complete", "truncated": False}
        t0 = time.time()
        try:
            cmap = self.stage_map()
            cands = self.stage_hunt(cmap)
            triaged = self.stage_triage(cmap, cands)
            results = self.stage_prove(triaged, cmap)
            self.stage_report(results)
        except Exception as e:
            status = {"status": "invalid", "reason": f"{type(e).__name__}: {e}"}
            raise
        finally:
            status.update(truncated=self.truncated, wall_seconds=round(time.time() - t0, 1),
                          finished=time.strftime("%Y-%m-%dT%H:%M:%S"))
            write_json(self.dir / "usage_summary.json", self.usage_summary())
            write_json(self.dir / "events.json", self.events)
            write_json(self.dir / "status.json", status)
            shutil.rmtree(self.base, ignore_errors=True)
        return status


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--benchmark", required=True)
    ap.add_argument("--grade", action="store_true", help="run harness/grade.py afterwards")
    ap.add_argument("--no-skeptic", action="store_true")
    ap.add_argument("--no-prover", action="store_true", help="ablation: report triaged claims without proof")
    ap.add_argument("--generalist", action="store_true", help="ablation: one generalist hunter per shard")
    ap.add_argument("--v3", action="store_true",
                    help="iteration 2 (D-040): generalist hunters + a second prover for unproven candidates")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--run-budget-usd", type=float, default=40.0)
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--effort", default=DEFAULT_EFFORT)
    ap.add_argument("--note", default="")
    ap.add_argument("--prompt-version", default=PROMPT_VERSION)
    a = ap.parse_args()
    suffix = "".join(s for s, on in (("-no-skeptic", a.no_skeptic), ("-no-prover", a.no_prover),
                                      ("-generalist", a.generalist)) if on)
    cfg = Config(benchmark=a.benchmark, no_skeptic=a.no_skeptic, no_prover=a.no_prover, workers=a.workers,
                 run_budget_usd=a.run_budget_usd, model=a.model, effort=a.effort, note=a.note,
                 prompt_version=a.prompt_version,
                 system=f"multi-{a.prompt_version}{suffix}",
                 **({"specialists": ["generalist"]} if a.generalist else {}))
    if a.v3:
        if a.generalist or a.no_prover:
            raise SystemExit("--v3 already uses generalist hunters and needs the prover")
        cfg.specialists, cfg.prove_attempts = ["generalist"], 2
        cfg.system = "multi-v3" + ("-no-skeptic" if a.no_skeptic else "")
    run = Run(cfg)
    status = run.execute()
    print(json.dumps({"run_dir": run.dir.relative_to(ROOT).as_posix(), **status,
                      "usage": run.usage_summary()["total"]}, indent=2))
    if a.grade:
        subprocess.run([grade.DEFAULT_PYTHON, str(ROOT / "harness" / "grade.py"), "--run-dir", str(run.dir)],
                       check=True)
        subprocess.run([grade.DEFAULT_PYTHON, str(ROOT / "harness" / "grade_claims.py"), "--run-dir",
                        str(run.dir)], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
