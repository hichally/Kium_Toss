"""Structure model."""

from __future__ import annotations
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class StructureState:
    symbol: str
    timeframe: str
    state: str
    trend_bias: str | None = None
    support_price: float | None = None
    resistance_price: float | None = None
    box_low: float | None = None
    box_high: float | None = None
    valid_from: datetime | None = None
    valid_to: datetime | None = None

