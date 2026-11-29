"""PreToolUse guard for pipeline agents: keeps every tool inside the agent's own workspace.

Claude Code runs this before each tool call (stdin = the call as JSON). It
  - logs the call to <BUGHUNT_AGENT_DIR>/tool_log.jsonl (an audit trail a skeptic can read),
  - denies file tools (Read/Write/Edit/Glob/Grep/NotebookEdit) whose path is outside the
    workspace (BUGHUNT_WORKSPACE),
  - denies Bash commands that could reach the hidden side or the internet: absolute paths
    other than the workspace, '..', home/temp variables, words like 'sealed' or 'vendor',
    and package installers or downloads (`pip install humanize` would fetch the original code).
`--restricted` already confines the file tools; this hook adds the Bash rules and the log.
Agents are not adversarial, so this targets accidental exploration; every call is logged,
and harness/audit.py re-checks the log after the run.
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from pathlib import Path

FILE_TOOLS = {"Read": "file_path", "Write": "file_path", "Edit": "file_path",
              "NotebookEdit": "notebook_path", "Glob": "path", "Grep": "path"}

BASH_DENY = [
    # ".." and "~" only as path parts: "..." or "~l.617" in prose or JSON text is fine (D-029)
    (r"(^|[\s'\"=/\\(])\.\.($|[\s'\";)/\\])", "parent-directory paths ('..') are not allowed"),
    (r"(?i)\b(sealed|vendor|manifest\.json|candidate_log|benchmark|runs[/\\])", "refers to project internals"),
    (r"(?i)\b(pip|pip3|uv|conda|poetry|easy_install)\b", "installing packages is not allowed"),
    (r"(?i)\b(curl|wget|Invoke-WebRequest|iwr|git|ssh|scp|ftp)\b", "network and git tools are not allowed"),
    (r"(?i)https?://|urllib|requests\b|http\.client|socket\b", "network access is not allowed"),
    (r"(?i)\$\{?(HOME|USERPROFILE|LOCALAPPDATA|APPDATA|TEMP|TMP|TMPDIR|PROGRAMDATA|OLDPWD)\b|%\w+%",
     "environment paths outside the workspace are not allowed"),
    (r"(^|[\s'\"=(])~($|[\s'\"/\\])", "home-directory paths are not allowed"),
    (r"(?i)\bfind\s+/(\s|$)", "searching the whole disk is not allowed"),
]
ABS_PATH = re.compile(r"(?i)(?<![\w.])([a-z]:[\\/][^\s'\"]*|/[a-z]/[^\s'\"]*|/(?:usr|etc|home|tmp|mnt|users)\b[^\s'\"]*)")


def norm(p: str) -> str:
    """Lower-case, forward slashes, git-bash '/c/x' -> 'c:/x'."""
    p = p.replace("\\", "/").lower()
    m = re.match(r"^/([a-z])/(.*)$", p)
    return f"{m.group(1)}:/{m.group(2)}" if m else p


def inside(path: str, workspace: str, cwd: str) -> bool:
    p = Path(path)
    if not p.is_absolute():
        p = Path(cwd) / p
    try:
        rp = norm(str(p.resolve()))
    except OSError:
        return False
    ws = norm(str(Path(workspace).resolve())).rstrip("/")
    return rp == ws or rp.startswith(ws + "/")


def own_tool_result(path: str, workspace: str) -> bool:
    """Claude Code saves a long tool output under ~/.claude/projects/<workspace path with every
    non-alphanumeric character as '-'>/<session>/tool-results/ and tells the agent to Read it.
    That folder belongs to this agent's own session, so reading it is allowed (D-029)."""
    proj = re.sub(r"[^A-Za-z0-9]", "-", str(Path(workspace).resolve()))
    root = norm(str(Path.home() / ".claude" / "projects" / proj)).rstrip("/")
    try:
        rp = norm(str(Path(path).resolve()))
    except OSError:
        return False
    return rp.startswith(root + "/") and "/tool-results/" in rp


def check(call: dict, workspace: str) -> str | None:
    """Reason to deny, or None to allow."""
    tool, inp = call.get("tool_name", ""), call.get("tool_input", {}) or {}
    cwd = call.get("cwd") or workspace
    if tool in FILE_TOOLS:
        target = inp.get(FILE_TOOLS[tool])
        if target and tool == "Read" and own_tool_result(target, workspace):
            return None
        if target and not inside(target, workspace, cwd):
            return f"{tool} outside the workspace is not allowed"
        pat = inp.get("pattern", "")
        if tool == "Glob" and (".." in pat or Path(pat).is_absolute()):
            return "Glob patterns must stay inside the workspace"
        return None
    if tool in ("Bash", "PowerShell"):
        cmd = inp.get("command", "")
        for rx, why in BASH_DENY:
            if re.search(rx, cmd):
                return why
        ws = norm(str(Path(workspace).resolve())).rstrip("/")
        for m in ABS_PATH.finditer(cmd):
            p = norm(m.group(1)).rstrip("/")
            if not (p == ws or p.startswith(ws + "/")):
                return f"absolute path outside the workspace: {m.group(1)}"
        return None
    return None


def main() -> None:
    call = json.loads(sys.stdin.read() or "{}")
    workspace = os.environ.get("BUGHUNT_WORKSPACE") or call.get("cwd", "")
    reason = check(call, workspace) if workspace else "guard misconfigured: no workspace"
    agent_dir = os.environ.get("BUGHUNT_AGENT_DIR")
    if agent_dir:
        rec = {"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "tool": call.get("tool_name"),
               "input": call.get("tool_input"), "decision": "deny" if reason else "allow"}
        if reason:
            rec["reason"] = reason
        with open(Path(agent_dir) / "tool_log.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
    if reason:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse", "permissionDecision": "deny",
            "permissionDecisionReason": f"Blocked by the bug-hunt sandbox: {reason}. "
                                        "Work only with files in your current directory."}}))


if __name__ == "__main__":
    main()
