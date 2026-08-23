"""Kiwoom feed adapter stub."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

from .base import CandleRecord, EventRecord, MarketAdapter, SymbolRecord


@dataclass(frozen=True)
class KiwoomCredentials:
    app_key: str = ""
    secret_key: str = ""
    environment: str = "mock"


class KiwoomAdapter(MarketAdapter):
    """Placeholder for Kiwoom data access.

    The adapter is intentionally mock-first so the pipeline can be wired
    before a real Kiwoom client is configured.
    """

    name = "kiwoom"
    provider_type = "primary"

    def __init__(self, credentials: KiwoomCredentials | None = None) -> None:
        self.credentials = credentials or KiwoomCredentials()

    def health(self) -> dict[str, str]:
        return {
            "source": "kiwoom",
            "environment": self.credentials.environment,
            "status": "stub",
        }

    def list_symbols(self) -> list[SymbolRecord]:
        return [
            SymbolRecord(
                market="KRX",
                exchange="KRX",
                symbol="005930",
                name="Samsung Electronics",
                asset_class="equity",
                sector="Technology",
                industry="Semiconductor",
            ),
            SymbolRecord(
                market="KRX",
                exchange="KRX",
                symbol="000660",
                name="SK hynix",
                asset_class="equity",
                sector="Technology",
                industry="Semiconductor",
            ),
        ]

    def get_candles(self, symbol: str, timeframe: str) -> list[CandleRecord]:
        now = datetime.now(timezone.utc)
        return [
            CandleRecord(
                market="KRX",
                exchange="KRX",
                symbol=symbol,
                timeframe=timeframe,
                timestamp_utc=now,
                timestamp_local=None,
                open=100.0,
                high=102.0,
                low=99.5,
                close=101.2,
                volume=12345.0,
                trade_value=1245678.0,
                source=self.name,
                quality_flag="OK",
                vendor_version="mock-1",
            )
        ]

    def stream(self, symbol: str, timeframe: str):  # pragma: no cover - placeholder
        yield from self.get_candles(symbol, timeframe)

    def get_event_data(self, symbol: str) -> list[EventRecord]:
        now = datetime.now(timezone.utc)
        return [
            EventRecord(
                event_type="disclosure",
                category="news",
                title=f"Mock event for {symbol}",
                body="Placeholder event data from Kiwoom adapter.",
                event_time=now,
                published_time=now,
                received_time=now,
                processed_time=now,
                source=self.name,
                sentiment="neutral",
                impact_direction="mixed",
                confidence=0.1,
            )
        ]
