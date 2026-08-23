# KiumToss

- 생성일자: `2026.08.22`
- 문서버전: `2026.08.22_5`

KiumToss is a market data, charting, and research workspace built around a shared engine and multiple providers.

## What it is

- A provider-agnostic market platform
- A multi-timeframe chart workspace
- A technique and analysis framework
- A storage and validation pipeline
- A realtime decision shell with optional fast-path execution

## Core ideas

- `timeframe` is the global standard across the entire program
- `symbol` and `provider` are always visible and traceable
- `기법` and `지표` are separate concepts
- one window should represent one coherent working intent
- higher timeframe structure can propagate into lower timeframe views
- realtime decision and post-trade analysis are separate branches

## Main branches

- Main
- Base Chart
- Techniques
- Analysis
- Storage
- Realtime
- Settings

## Data flow

`raw ingest -> normalize -> event -> feature -> signal -> research`

## What is included first

- raw ingestion
- normalization
- canonical storage
- multi-timeframe chart shell
- analysis shell
- realtime decision shell
- report and improvement logging

## Document rule

- All markdown files include `생성일자` and `문서버전`
- Same-day updates use `_1`, `_2`, `_3`, `_4`, `_5` suffixes
