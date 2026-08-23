"""Event-symbol mapping and candidate scoring."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from ..storage import ensure_storage_tree, timestamped_path, write_jsonl


def map_event_to_symbol(
    event_id: str,
    symbol: str,
    match_score: float,
    match_method: str = "bootstrap",
    root: Path | None = None,
) -> dict[str, Any]:
    roots = ensure_storage_tree(root)
    mapping_dir = roots["events"] / "event_symbol_map"
    mapping_dir.mkdir(parents=True, exist_ok=True)
    mapping_path = timestamped_path(mapping_dir, "mapping")
    record = {
        "event_id": event_id,
        "symbol": symbol,
        "match_score": match_score,
        "match_method": match_method,
    }
    write_jsonl(mapping_path, record)
    return {
        "stage": "mapping",
        "status": "accepted",
        "mapping_path": str(mapping_path),
        "record": record,
    }


def score_candidate(
    symbol: str,
    timeframe: str,
    score: float,
    score_model: str = "bootstrap",
    reason: str = "",
    root: Path | None = None,
) -> dict[str, Any]:
    roots = ensure_storage_tree(root)
    candidate_dir = roots["research"] / "candidate_score"
    candidate_dir.mkdir(parents=True, exist_ok=True)
    candidate_path = timestamped_path(candidate_dir, symbol)
    record = {
        "symbol": symbol,
        "timeframe": timeframe,
        "score": score,
        "score_model": score_model,
        "reason": reason,
    }
    write_jsonl(candidate_path, record)
    return {
        "stage": "candidate",
        "status": "accepted",
        "candidate_path": str(candidate_path),
        "record": record,
    }
