"""Common adapter interfaces and canonical records."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any, Protocol, runtime_checkable


@dataclass(frozen=True)
class RawPayload:
    """Unmodified payload plus provenance."""

    source: str
    endpoint: str
    received_at: datetime
    payload: Any


@dataclass(frozen=True)
class CandleRecord:
    """Canonical OHLCV candle."""

    market: str
    exchange: str
    symbol: str
    timeframe: str
    timestamp_utc: datetime
    timestamp_local: datetime | None
    open: float
    high: float
    low: float
    close: float
    volume: float
    trade_value: float = 0.0
    source: str = ""
    quality_flag: str = "OK"
    vendor_version: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class SymbolRecord:
    """Canonical symbol master record."""

    market: str
    exchange: str
    symbol: str
    name: str = ""
    asset_class: str = ""
    sector: str = ""
    industry: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class EventRecord:
    """Canonical event record."""

    event_type: str
    category: str
    title: str
    body: str = ""
    event_time: datetime | None = None
    published_time: datetime | None = None
    received_time: datetime | None = None
    processed_time: datetime | None = None
    source: str = ""
    sentiment: str = ""
    impact_direction: str = ""
    confidence: float | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@runtime_checkable
class MarketAdapter(Protocol):
    name: str
    provider_type: str

    def health(self) -> dict[str, str]: ...
    def list_symbols(self) -> list[SymbolRecord]: ...
    def get_candles(self, symbol: str, timeframe: str) -> list[CandleRecord]: ...
    def stream(self, symbol: str, timeframe: str): ...
    def get_event_data(self, symbol: str) -> list[EventRecord]: ...


def utc_now() -> datetime:
    return datetime.now(timezone.utc)
