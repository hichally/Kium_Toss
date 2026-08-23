"""Event handling and mapping."""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

from ..schema import Event
from ..storage import ensure_storage_tree, timestamped_path, write_jsonl


def register_event(event: Event | dict[str, Any], root: Path | None = None) -> dict[str, Any]:
    roots = ensure_storage_tree(root)
    event_dir = roots["events"] / "event_fact"
    event_dir.mkdir(parents=True, exist_ok=True)
    event_path = timestamped_path(event_dir, "event")
    write_jsonl(event_path, event)
    payload = asdict(event) if hasattr(event, "__dataclass_fields__") else event
    return {
        "stage": "event",
        "status": "accepted",
        "event_path": str(event_path),
        "record": payload,
    }
