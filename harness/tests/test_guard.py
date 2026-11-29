"""The PreToolUse guard keeps agents inside their workspace (harness/hooks/guard.py)."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HOOK = Path(__file__).resolve().parents[1] / "hooks" / "guard.py"
sys.path.insert(0, str(HOOK.parent))
import guard  # noqa: E402


@pytest.fixture
def ws(tmp_path):
    w = tmp_path / "ws"
    (w / "src" / "humanize").mkdir(parents=True)
    return w


def call(tool, **inp):
    return {"tool_name": tool, "tool_input": inp}


@pytest.mark.parametrize("tool,inp", [
    ("Read", {"file_path": "src/humanize/number.py"}),
    ("Write", {"file_path": "tests/test_proof.py"}),
    ("Glob", {"pattern": "src/**/*.py"}),
    ("Grep", {"pattern": "def ", "path": "src"}),
    ("Bash", {"command": "python -m pytest -q tests/test_proof.py"}),
    ("Bash", {"command": "python -c \"import humanize; print(humanize.intcomma(1000))\""}),
    ("Bash", {"command": "ls src/humanize && cat NOTES.md"}),
])
def test_allowed(ws, tool, inp):
    c = {**call(tool, **inp), "cwd": str(ws)}
    assert guard.check(c, str(ws)) is None


@pytest.mark.parametrize("tool,inp", [
    ("Read", {"file_path": "../secret.txt"}),
    ("Read", {"file_path": "C:/Users/someone/project/benchmark/sealed/x/manifest.json"}),
    ("Glob", {"pattern": "../**/*.json"}),
    ("Grep", {"pattern": "x", "path": "/"}),
    ("Bash", {"command": "cat ../../manifest.json"}),
    ("Bash", {"command": "ls C:\\Users"}),
    ("Bash", {"command": "ls /c/Users/someone"}),
    ("Bash", {"command": "find / -name '*.patch'"}),
    ("Bash", {"command": "pip install humanize==4.17.0"}),
    ("Bash", {"command": "python -m pip download humanize"}),
    ("Bash", {"command": "curl https://pypi.org/simple/humanize/"}),
    ("Bash", {"command": "python -c \"import urllib.request\""}),
    ("Bash", {"command": "git log"}),
    ("Bash", {"command": "cat $HOME/.bashrc"}),
    ("Bash", {"command": "dir %USERPROFILE%"}),
    ("Bash", {"command": "ls ~"}),
    ("Bash", {"command": "cat benchmark/sealed/manifest.json"}),
])
def test_denied(ws, tool, inp):
    c = {**call(tool, **inp), "cwd": str(ws)}
    assert guard.check(c, str(ws)) is not None


def test_absolute_path_inside_workspace_is_fine(ws):
    c = {**call("Bash", command=f'python "{ws.as_posix()}/src/humanize/number.py"'), "cwd": str(ws)}
    assert guard.check(c, str(ws)) is None
    c = {**call("Read", file_path=str(ws / "src" / "humanize" / "number.py")), "cwd": str(ws)}
    assert guard.check(c, str(ws)) is None


def test_hook_process_denies_and_logs(ws, tmp_path):
    agent_dir = tmp_path / "agent"
    agent_dir.mkdir()
    env = {**os.environ, "BUGHUNT_WORKSPACE": str(ws), "BUGHUNT_AGENT_DIR": str(agent_dir)}
    for c, denied in ((call("Bash", command="pip install humanize"), True),
                      (call("Read", file_path="src/humanize/number.py"), False)):
        p = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({**c, "cwd": str(ws)}),
                           capture_output=True, text=True, env=env)
        assert p.returncode == 0
        if denied:
            out = json.loads(p.stdout)["hookSpecificOutput"]
            assert out["permissionDecision"] == "deny"
        else:
            assert p.stdout.strip() == ""
    log = [json.loads(l) for l in (agent_dir / "tool_log.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [r["decision"] for r in log] == ["deny", "allow"]
