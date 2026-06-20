from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping
from uuid import uuid4


DEFAULT_HISTORY_PATH = Path("data/agent_runs.jsonl")


def append_run(
    user_text: str,
    payload: Mapping[str, Any],
    result: Mapping[str, Any],
    history_path: Path = DEFAULT_HISTORY_PATH,
) -> dict:
    history_path.parent.mkdir(parents=True, exist_ok=True)
    record = {
        "id": str(uuid4()),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "text": user_text,
        "payload": payload,
        "status": result.get("status", "unknown"),
        "agent": result.get("agent", "orchestrator"),
        "result": result,
    }
    with history_path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    return record


def list_runs(limit: int = 20, history_path: Path = DEFAULT_HISTORY_PATH) -> list[dict]:
    if limit <= 0 or not history_path.exists():
        return []

    records: list[dict] = []
    with history_path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError:
                records.append({"status": "corrupt", "raw": line})

    return records[-limit:][::-1]
