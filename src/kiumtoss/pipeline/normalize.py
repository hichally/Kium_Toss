"""Normalization into canonical records."""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

from ..schema import Candle
from ..storage import ensure_storage_tree, timestamped_path, write_jsonl


def normalize_candle(source: str, candle: Any, root: Path | None = None) -> dict[str, Any]:
    roots = ensure_storage_tree(root)
    normalized_dir = roots["normalized"] / "candle_1m" / source
    normalized_dir.mkdir(parents=True, exist_ok=True)
    normalized_path = timestamped_path(normalized_dir, "candle")

    write_jsonl(normalized_path, candle)
    record = asdict(candle) if hasattr(candle, "__dataclass_fields__") else candle
    return {
        "stage": "normalize",
        "source": source,
        "status": "accepted",
        "normalized_path": str(normalized_path),
        "record": record,
    }
