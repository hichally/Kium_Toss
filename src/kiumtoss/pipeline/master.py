"""Symbol master reconciliation across providers."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable

from ..adapters.base import MarketAdapter
from ..storage import ensure_storage_tree, timestamped_path, write_jsonl


@dataclass(frozen=True)
class SymbolMasterBuildReport:
    stage: str
    status: str
    master_path: str
    comparison_path: str
    source_counts: dict[str, int]
    shared_symbols: list[str]
    shared_symbol_count: int
    record_count: int
    records: list[dict[str, Any]]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def build_symbol_master(
    adapters: Iterable[MarketAdapter],
    root: Path | None = None,
) -> SymbolMasterBuildReport:
    """Merge provider symbol lists into a canonical master snapshot."""

    roots = ensure_storage_tree(root)
    master_dir = roots["normalized"] / "master"
    comparison_dir = roots["research"] / "source_coverage"
    master_dir.mkdir(parents=True, exist_ok=True)
    comparison_dir.mkdir(parents=True, exist_ok=True)

    master_path = timestamped_path(master_dir, "symbol_master")
    comparison_path = timestamped_path(comparison_dir, "source_coverage")

    merged: dict[str, dict[str, Any]] = {}
    source_counts: dict[str, int] = {}

    for adapter in adapters:
        symbols = adapter.list_symbols()
        source_counts[adapter.name] = len(symbols)
        for symbol in symbols:
            payload = symbol.to_dict() if hasattr(symbol, "to_dict") else dict(symbol)
            key = "|".join(
                [
                    str(payload.get("market", "")),
                    str(payload.get("exchange", "")),
                    str(payload.get("symbol", "")),
                ]
            )
            record = merged.setdefault(
                key,
                {
                    "market": payload.get("market", ""),
                    "exchange": payload.get("exchange", ""),
                    "symbol": payload.get("symbol", ""),
                    "canonical_symbol": payload.get("canonical_symbol") or payload.get("symbol", ""),
                    "name": payload.get("name", ""),
                    "asset_class": payload.get("asset_class", ""),
                    "sector": payload.get("sector", ""),
                    "industry": payload.get("industry", ""),
                    "sources": [],
                },
            )
            record["sources"].append(adapter.name)
            if payload.get("name") and not record.get("name"):
                record["name"] = payload["name"]
            if payload.get("asset_class") and not record.get("asset_class"):
                record["asset_class"] = payload["asset_class"]
            if payload.get("sector") and not record.get("sector"):
                record["sector"] = payload["sector"]
            if payload.get("industry") and not record.get("industry"):
                record["industry"] = payload["industry"]

    records = []
    shared_symbols: list[str] = []
    for key in sorted(merged):
        record = merged[key]
        record["source_count"] = len(record["sources"])
        record["primary_source"] = record["sources"][0] if record["sources"] else ""
        if record["source_count"] > 1:
            shared_symbols.append(record["symbol"])
        records.append(record)

    write_jsonl(master_path, {"snapshot_type": "symbol_master", "record_count": len(records)})
    for record in records:
        write_jsonl(master_path, record)

    write_jsonl(
        comparison_path,
        {
            "source_counts": source_counts,
            "shared_symbols": shared_symbols,
            "unique_symbol_count": len(records),
            "shared_symbol_count": len(shared_symbols),
        },
    )

    return SymbolMasterBuildReport(
        stage="master",
        status="accepted",
        master_path=str(master_path),
        comparison_path=str(comparison_path),
        source_counts=source_counts,
        shared_symbols=shared_symbols,
        shared_symbol_count=len(shared_symbols),
        record_count=len(records),
        records=records,
    )
