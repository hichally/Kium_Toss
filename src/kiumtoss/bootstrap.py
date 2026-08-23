"""Bootstrap orchestration for today's end-to-end skeleton."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from .adapters.kiwoom import KiwoomAdapter
from .adapters.toss import TossAdapter
from .pipeline.event import register_event
from .pipeline.feature import compute_features
from .pipeline.ingest import ingest_raw
from .pipeline.master import build_symbol_master
from .pipeline.mapping import map_event_to_symbol, score_candidate
from .pipeline.normalize import normalize_candle
from .pipeline.research import register_case


@dataclass(frozen=True)
class BootstrapReport:
    master: dict[str, Any]
    kiwoom_status: dict[str, str]
    toss_status: dict[str, str]
    ingest: dict[str, Any]
    normalize: dict[str, Any]
    event: dict[str, Any]
    mapping: dict[str, Any]
    feature: dict[str, Any]
    candidate: dict[str, Any]
    research: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def run_bootstrap(root: Path | None = None) -> BootstrapReport:
    """Run the bootstrap pipeline using mock adapter data."""

    kiwoom = KiwoomAdapter()
    toss = TossAdapter()
    master_result = build_symbol_master([kiwoom, toss], root=root)
    sample_source = kiwoom.name
    sample_symbol = master_result.shared_symbols[0] if master_result.shared_symbols else "005930"
    sample_timeframe = "1m"
    candle = kiwoom.get_candles(sample_symbol, sample_timeframe)[0]
    event = kiwoom.get_event_data(sample_symbol)[0]

    ingest_result = ingest_raw(sample_source, {"sample": "bootstrap"}, root=root)
    normalize_result = normalize_candle(sample_source, candle, root=root)
    event_result = register_event(event, root=root)
    mapping_result = map_event_to_symbol(
        event_id="bootstrap-event",
        symbol=sample_symbol,
        match_score=0.1,
        root=root,
    )
    feature_result = compute_features(sample_symbol, sample_timeframe, candle=candle, root=root)
    candidate_result = score_candidate(
        symbol=sample_symbol,
        timeframe=sample_timeframe,
        score=0.42,
        reason="bootstrap sample",
        root=root,
    )
    research_result = register_case("bootstrap-candidate", root=root)

    return BootstrapReport(
        master=master_result.to_dict(),
        kiwoom_status=kiwoom.health(),
        toss_status=toss.health(),
        ingest=ingest_result.__dict__,
        normalize=normalize_result,
        event=event_result,
        mapping=mapping_result,
        feature=feature_result,
        candidate=candidate_result,
        research=research_result,
    )
