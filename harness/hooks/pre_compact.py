"""PreCompact hook: log every compaction of a pipeline agent (for the Tokens page)."""

import json
import os
import sys
import time
from pathlib import Path

try:
    data = json.load(sys.stdin)
except Exception:
    data = {}
agent_dir = os.environ.get("BUGHUNT_AGENT_DIR")
if agent_dir:
    rec = {
        "time": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "role": os.environ.get("BUGHUNT_ROLE"),
        "trigger": data.get("trigger"),  # "auto" or "manual"
        "session_id": data.get("session_id"),
    }
    with open(Path(agent_dir) / "compactions.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")
sys.exit(0)
