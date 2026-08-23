"""Feature computation."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from ..storage import ensure_storage_tree, timestamped_path, write_jsonl


def compute_features(
    symbol: str,
    timeframe: str,
    candle: Any | None = None,
    root: Path | None = None,
) -> dict[str, Any]:
    roots = ensure_storage_tree(root)
    feature_dir = roots["features"] / "feature_snapshot" / symbol
    feature_dir.mkdir(parents=True, exist_ok=True)
    feature_path = timestamped_path(feature_dir, timeframe)
    record = {
        "symbol": symbol,
        "timeframe": timeframe,
        "rsi": None,
        "vwap": None,
        "atr": None,
        "rs": None,
        "mtf_force": None,
        "volume_zscore": None,
        "regime": "unknown",
        "source_version": "bootstrap",
    }
    if candle is not None:
        record["close"] = getattr(candle, "close", None) if not isinstance(candle, dict) else candle.get("close")
    write_jsonl(feature_path, record)
    return {
        "stage": "feature",
        "symbol": symbol,
        "timeframe": timeframe,
        "status": "accepted",
        "feature_path": str(feature_path),
        "record": record,
    }
