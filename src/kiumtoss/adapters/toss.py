"""Toss feed adapter stub."""

from __future__ import annotations

from datetime import datetime, timezone

from .base import CandleRecord, EventRecord, MarketAdapter, SymbolRecord


class TossAdapter(MarketAdapter):
    """Placeholder for Toss data access."""

    name = "toss"
    provider_type = "secondary"

    def health(self) -> dict[str, str]:
        return {"source": self.name, "status": "stub"}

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
            )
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
                open=100.2,
                high=102.1,
                low=99.8,
                close=101.0,
                volume=11888.0,
                trade_value=1199980.0,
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
                event_type="news",
                category="market",
                title=f"Mock event for {symbol}",
                body="Placeholder event data from Toss adapter.",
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
