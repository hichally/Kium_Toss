"""Signal model."""

from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class SignalSnapshot:
    symbol: str
    timeframe: str
    timestamp_utc: datetime
    signal_type: str
    score: float
    decision: str
    reason: str = ""
    signal_version: str = ""

