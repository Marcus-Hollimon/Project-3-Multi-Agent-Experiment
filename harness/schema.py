"""Tiny JSON Schema checker for the agent outputs in agents/schemas/ (no extra dependency).

Supports the subset the schemas use: type, required, properties, items, enum, minLength.
Unknown extra keys are allowed (agents may add notes); missing or mistyped required keys are not.
"""

from __future__ import annotations

import json
from pathlib import Path

SCHEMAS = Path(__file__).resolve().parent.parent / "agents" / "schemas"
TYPES = {"object": dict, "array": list, "string": str, "integer": int, "number": (int, float),
         "boolean": bool}


def load(name: str) -> dict:
    return json.loads((SCHEMAS / f"{name}.json").read_text(encoding="utf-8"))


def errors(value, schema: dict, path: str = "$") -> list[str]:
    out = []
    t = schema.get("type")
    if t:
        ok = isinstance(value, TYPES[t]) and not (t in ("integer", "number") and isinstance(value, bool))
        if not ok:
            return [f"{path}: expected {t}, got {type(value).__name__}"]
    if "enum" in schema and value not in schema["enum"]:
        out.append(f"{path}: {value!r} not in {schema['enum']}")
    if isinstance(value, str) and len(value) < schema.get("minLength", 0):
        out.append(f"{path}: empty string")
    if isinstance(value, dict):
        for k in schema.get("required", []):
            if k not in value:
                out.append(f"{path}: missing '{k}'")
        for k, sub in schema.get("properties", {}).items():
            if k in value:
                out += errors(value[k], sub, f"{path}.{k}")
    if isinstance(value, list) and "items" in schema:
        for i, item in enumerate(value):
            out += errors(item, schema["items"], f"{path}[{i}]")
    return out


def read_valid(file: Path, name: str) -> tuple[dict | None, list[str]]:
    """Parse an agent's output file and check it against agents/schemas/<name>.json."""
    if not file.is_file():
        return None, [f"{file.name} was not written"]
    try:
        data = json.loads(file.read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        return None, [f"{file.name} is not valid JSON: {e}"]
    errs = errors(data, load(name))
    return (data if not errs else None), errs
