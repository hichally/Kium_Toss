# KiumToss Architecture

- 생성일자: `2026.08.22`
- 문서버전: `2026.08.22_5`

## System Goal

KiumToss is a provider-agnostic market analysis platform centered on shared charting, storage, analysis, and realtime decision branches.

## Architecture Principles

- Separate structure by intent, not by raw feature count
- Keep one window = one working context
- Keep `timeframe`, `symbol`, and `provider` consistent across layers
- Preserve raw data immutably
- Keep techniques and indicators separate
- Allow realtime decisioning without mandatory storage when latency matters

## Main Layers

### 1. Adapters

Provider-specific ingestion and symbol mapping.

- Kiwoom
- Toss
- Upbit
- Binance
- future providers

### 2. Pipeline

Shared transformation stages.

- raw ingest
- normalization
- event extraction
- feature building
- signal preparation

### 3. Storage

Persistent layers for raw and derived artifacts.

- raw archive
- normalized store
- event store
- feature store
- research registry

### 4. Chart Engine

Shared rendering engine for all providers.

- base chart
- multi-timeframe overlay
- structure propagation
- pivot / trendline overlay

### 5. Analysis

Workflows for buy reason, sell reason, post-analysis, and improvement logging.

### 6. Realtime Decision

Fast-path decision branch with optional skip-store and cache modes.

### 7. UI Shell

Window and navigation layer that connects all branches.

## Data Flow

`provider adapter -> ingest -> normalize -> store -> chart / realtime / analysis`

## UI Flow

`main tree -> branch -> window -> sub-branch -> detail panel`

## Critical Separation Rules

- raw vs derived
- technique vs indicator
- realtime vs post-analysis
- storage vs decision
- provider-specific vs canonical

## Design Questions the Architecture Must Answer

- What is happening now?
- Which branch should the user open next?
- Which technique supports the current reading?
- Should storage happen now or be skipped?
- What should be preserved for later validation?

## Version Rule

- Every markdown file carries `생성일자` and `문서버전`
- Same-day revisions increment `_1`, `_2`, `_3`, `_4`, `_5`
