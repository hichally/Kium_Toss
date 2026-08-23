"""Rendering entrypoints for the chart surface."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ChartRenderState:
    provider: str
    source_symbol: str
    canonical_symbol: str
    timeframe: str
    latest_time: str
    signal: str
    signal_color: str
    level_state: str
    indicator_state: str
    latency_ms: int


def render_placeholder() -> ChartRenderState:
    return ChartRenderState(
        provider="Kiwoom",
        source_symbol="005930",
        canonical_symbol="005930",
        timeframe="1m",
        latest_time="2026-08-22 15:20:00",
        signal="WATCH",
        signal_color="#2f6fed",
        level_state="complete",
        indicator_state="provisional",
        latency_ms=42,
    )
