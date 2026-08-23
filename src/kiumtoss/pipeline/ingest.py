"""Raw ingestion entrypoints."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from ..adapters.base import RawPayload
from ..storage import ensure_storage_tree, timestamped_path, write_jsonl


@dataclass(frozen=True)
class IngestResult:
    source: str
    stage: str
    status: str
    raw_path: str
    normalized_path: str | None = None


def ingest_raw(source: str, payload: Any, root: Path | None = None) -> IngestResult:
    roots = ensure_storage_tree(root)
    raw_dir = roots["raw"] / source
    raw_dir.mkdir(parents=True, exist_ok=True)
    raw_path = timestamped_path(raw_dir, "raw")
    record = RawPayload(
        source=source,
        endpoint="bootstrap",
        received_at=datetime.now(timezone.utc),
        payload=payload,
    )
    write_jsonl(raw_path, record)
    return IngestResult(
        source=source,
        stage="ingest",
        status="accepted",
        raw_path=str(raw_path),
    )
