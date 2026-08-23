"""Shared adapter types."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class ProviderInfo:
    name: str
    provider_type: str
    source_symbol: str
    canonical_symbol: str
    market: str
    asset_class: str
    latest_time: datetime | None = None
    feed_status: str = "unknown"

