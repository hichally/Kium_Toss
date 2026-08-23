"""Symbol model."""

from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class Symbol:
    market: str
    exchange: str
    symbol: str
    canonical_symbol: str
    name: str = ""
    asset_class: str = ""
    source: str = ""
    source_type: str = ""

