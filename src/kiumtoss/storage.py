"""Filesystem-backed storage helpers for bootstrap ingestion."""

from __future__ import annotations

import json
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .paths import event_root, feature_root, normalized_root, raw_root, research_root


def storage_roots(root: Path | None = None) -> dict[str, Path]:
    return {
        "raw": raw_root(root),
        "normalized": normalized_root(root),
        "features": feature_root(root),
        "events": event_root(root),
        "research": research_root(root),
    }


def ensure_storage_tree(root: Path | None = None) -> dict[str, Path]:
    roots = storage_roots(root)
    for path in roots.values():
        path.mkdir(parents=True, exist_ok=True)
    return roots


def _json_default(value: Any) -> Any:
    if isinstance(value, datetime):
        return value.isoformat()
    if hasattr(value, "to_dict"):
        return value.to_dict()
    if hasattr(value, "__dict__"):
        return dict(value.__dict__)
    return str(value)


def write_jsonl(path: Path, record: Any) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = asdict(record) if hasattr(record, "__dataclass_fields__") else record
    with path.open("a", encoding="utf-8") as fp:
        fp.write(json.dumps(payload, ensure_ascii=False, default=_json_default))
        fp.write("\n")
    return path


def timestamped_path(base: Path, prefix: str, suffix: str = ".jsonl") -> Path:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    return base / f"{prefix}_{stamp}{suffix}"
