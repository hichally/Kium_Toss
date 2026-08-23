"""Feature model."""

from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class FeatureSnapshot:
    symbol: str
    timeframe: str
    timestamp_utc: datetime
    feature_version: str
    rsi: float | None = None
    macd: float | None = None
    vwap: float | None = None
    atr: float | None = None
    rs: float | None = None
    mtf_force: float | None = None
    volume_zscore: float | None = None
    regime: str | None = None

