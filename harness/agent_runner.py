"""Run one pipeline agent through Claude Code headless (D-008), with:

- model and effort fixed per D-015 (claude-sonnet-5-5, medium) unless overridden,
- auto-compaction at 300k tokens of context (D-019, `--autocompact`),
- a state file, NOTES.md, in the agent's working directory. The agent is told to keep it
  current; after every compaction a SessionStart hook puts NOTES.md back into its context,
- a PreCompact hook that logs every compaction to <agent_dir>/compactions.jsonl,
- a PreToolUse guard (hooks/guard.py) that keeps every tool inside the workspace, blocks
  installs and network use, and logs every tool call to <agent_dir>/tool_log.jsonl,
- isolation: the workspace lives OUTSIDE this repo (so this project's CLAUDE.md, specs and
  the sealed answer key are never in its context), user/project settings are not loaded,
  and only the listed tools are allowed,
- token usage written to <agent_dir>/usage.json (spec 04, "Token tracking").

Usage from code:
    from harness.agent_runner import run_agent
    result = run_agent(role="hunter-boundary", prompt="...", workdir=Path(...), agent_dir=Path(...))
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOKS = ROOT / "harness" / "hooks"

DEFAULT_MODEL = "claude-sonnet-5-5"   # D-015
DEFAULT_EFFORT = "medium"             # D-015
DEFAULT_COMPACT_AT = 300_000          # D-019: auto-compact window, in tokens
DEFAULT_TOOLS = ["Read", "Write", "Edit", "Glob", "Grep", "Bash"]

STATE_FILE_PROTOCOL = """\
## State file protocol (required)
You have a state file, NOTES.md, in your working directory. Your context may be automatically
compacted during long tasks, and anything not in NOTES.md can be lost when that happens.
- Create NOTES.md at the start with: Goal, Plan, Done, Findings so far, Next.
- Update it after every meaningful step (each file reviewed, each finding, each test result).
  Keep it short: facts, file paths, ids, and results, not prose.
- If you are told your context was compacted, NOTES.md is your memory: trust it, continue from
  its "Next" item, and do not redo work it lists as done.
"""


def claude_exe() -> str:
    found = shutil.which("claude")
    if found:
        return found
    p = Path(os.environ["LOCALAPPDATA"]) / "Microsoft/WinGet/Packages" / \
        "Anthropic.ClaudeCode_Microsoft.Winget.Source_8wekyb3d8bbwe" / "claude.exe"
    if p.exists():
        return str(p)
    raise FileNotFoundError("Claude Code CLI not found")


def _hook_cmd(script: str) -> str:
    py = Path(sys.executable).as_posix()
    return f'"{py}" "{(HOOKS / script).as_posix()}"'


def hook_settings() -> dict:
    return {
        "hooks": {
            "PreToolUse": [{"matcher": "*",
                            "hooks": [{"type": "command", "command": _hook_cmd("guard.py")}]}],
            "PreCompact": [{"hooks": [{"type": "command", "command": _hook_cmd("pre_compact.py")}]}],
            "SessionStart": [{"matcher": "compact",
                              "hooks": [{"type": "command", "command": _hook_cmd("after_compact.py")}]}],
        }
    }


def _assert_outside_repo(workdir: Path) -> None:
    w = workdir.resolve()
    if w == ROOT or ROOT in w.parents:
        raise ValueError(f"agent workspace {w} is inside the project repo; CLAUDE.md and specs would leak in")


def run_agent(
    role: str,
    prompt: str,
    workdir: Path,
    agent_dir: Path,
    model: str = DEFAULT_MODEL,
    effort: str = DEFAULT_EFFORT,
    compact_at: int = DEFAULT_COMPACT_AT,
    tools: list[str] | None = None,
    max_budget_usd: float | None = None,
    timeout_s: int = 3600,
    system_append: str = "",
    python_src: bool = True,
) -> dict:
    """python_src: put the venv's python first on PATH and the workspace's src/ on PYTHONPATH,
    so `python -c "import humanize"` and `python -m pytest` work on the agent's copy."""
    workdir, agent_dir = Path(workdir), Path(agent_dir)
    _assert_outside_repo(workdir)
    workdir.mkdir(parents=True, exist_ok=True)
    agent_dir.mkdir(parents=True, exist_ok=True)

    # The live settings file holds absolute local paths, so it lives next to the workspace
    # (outside the repo). The record gets a copy with machine-specific paths replaced.
    settings_text = json.dumps(hook_settings(), indent=2)
    settings_path = workdir.parent / f"{workdir.name}.settings.json"
    settings_path.write_text(settings_text, encoding="utf-8")
    redacted = settings_text.replace(Path(sys.executable).parent.parent.as_posix(), "<venv>").replace(
        ROOT.as_posix(), "<repo>")
    (agent_dir / "settings.json").write_text(redacted, encoding="utf-8")
    (agent_dir / "prompt.md").write_text(prompt, encoding="utf-8")

    tools = tools or DEFAULT_TOOLS
    cmd = [
        claude_exe(), "-p", prompt,
        "--output-format", "json",
        "--model", model,
        "--effort", effort,
        "--autocompact", str(compact_at),
        "--settings", str(settings_path),
        "--restricted",                   # file tools confined to the workspace
        "--setting-sources", "",          # ignore user/project/local settings files
        "--strict-mcp-config",            # no MCP servers
        "--no-session-persistence",
        "--tools", ",".join(tools),
        "--allowedTools", ",".join(tools),
        "--permission-mode", "dontAsk",
        "--append-system-prompt", STATE_FILE_PROTOCOL + ("\n" + system_append if system_append else ""),
    ]
    if max_budget_usd is not None:
        cmd += ["--max-budget-usd", str(max_budget_usd)]

    env = dict(os.environ)
    env["BUGHUNT_AGENT_DIR"] = str(agent_dir)
    env["BUGHUNT_ROLE"] = role
    env["BUGHUNT_WORKSPACE"] = str(workdir.resolve())
    if python_src:
        env["PATH"] = str(Path(sys.executable).parent) + os.pathsep + env.get("PATH", "")
        env["PYTHONPATH"] = str(workdir.resolve() / "src")
        env["PYTHONDONTWRITEBYTECODE"] = "1"

    t0 = time.time()
    p = subprocess.run(cmd, cwd=workdir, env=env, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=timeout_s)
    wall = time.time() - t0
    (agent_dir / "raw_stdout.json").write_text(p.stdout, encoding="utf-8")
    if p.stderr:
        (agent_dir / "stderr.txt").write_text(p.stderr, encoding="utf-8")

    try:
        out = json.loads(p.stdout)
    except json.JSONDecodeError:
        out = {"is_error": True, "result": p.stdout[-2000:], "usage": {}}

    compactions = []
    cpath = agent_dir / "compactions.jsonl"
    if cpath.exists():
        compactions = [json.loads(l) for l in cpath.read_text(encoding="utf-8").splitlines() if l.strip()]

    u = out.get("usage", {}) or {}
    usage = {
        "role": role, "model": model, "effort": effort, "compact_at": compact_at,
        "input_tokens": u.get("input_tokens", 0),
        "output_tokens": u.get("output_tokens", 0),
        "cache_read_input_tokens": u.get("cache_read_input_tokens", 0),
        "cache_creation_input_tokens": u.get("cache_creation_input_tokens", 0),
        "cost_usd": out.get("total_cost_usd"),
        "num_turns": out.get("num_turns"),
        "wall_seconds": round(wall, 1),
        "compactions": len(compactions),
        "is_error": out.get("is_error", True),
        "exit_code": p.returncode,
        "model_usage": out.get("modelUsage", {}),
    }
    (agent_dir / "usage.json").write_text(json.dumps(usage, indent=2), encoding="utf-8")
    notes = workdir / "NOTES.md"
    if notes.exists():
        shutil.copy2(notes, agent_dir / "NOTES.md")
    return {"result": out.get("result", ""), "usage": usage, "compactions": compactions, "raw": out}
