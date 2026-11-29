"""SessionStart hook (matcher "compact"): right after a compaction, put the agent's
state file NOTES.md back into its context so it can continue where it left off."""

import json
import os
import sys
import time
from pathlib import Path

try:
    data = json.load(sys.stdin)
except Exception:
    data = {}
cwd = Path(data.get("cwd") or os.getcwd())
notes = cwd / "NOTES.md"
body = notes.read_text(encoding="utf-8") if notes.exists() else "(NOTES.md does not exist yet.)"

agent_dir = os.environ.get("BUGHUNT_AGENT_DIR")
if agent_dir:
    with open(Path(agent_dir) / "compactions.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps({"time": time.strftime("%Y-%m-%dT%H:%M:%S"), "event": "notes_reinjected",
                            "notes_chars": len(body)}) + "\n")

msg = (
    "Your context was just compacted. Your state file NOTES.md is reproduced below; it is your "
    "memory of the task. Continue from its 'Next' item and do not redo work listed as done.\n\n"
    "----- NOTES.md -----\n" + body + "\n----- end NOTES.md -----"
)
print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": msg}}))
sys.exit(0)
