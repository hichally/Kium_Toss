# Branch Matrix 2026-08-23

## Purpose

Keep `main` stable while feature work lands in isolated unit branches and is merged through `integration`.

## Branch Roles

- `main`
  - Stable baseline
  - Always runnable
  - Only receives reviewed merges
- `integration`
  - Merge queue for completed feature branches
  - Used to validate cross-feature compatibility
- `feature/master-symbol`
  - Provider symbol reconciliation
  - Point-in-time symbol master snapshot
- `feature/raw-ingest`
  - Raw payload capture
  - Source provenance and immutable storage
- `feature/normalize-candle`
  - Canonical candle normalization
  - OHLCV standardization and quality flags
- `feature/event-mapping`
  - Event to symbol matching
  - Event timing alignment and confidence scoring
- `feature/feature-engine`
  - Derived indicators and feature snapshots
  - Versioned feature outputs
- `feature/research-storage`
  - Research case storage
  - Candidate scoring and analysis snapshots
- `feature/realtime-shell`
  - Fast-path runtime shell
  - Optional skip-store and cache modes
- `feature/kiwoom-connector`
  - Real Kiwoom API integration
  - Auth/session handling and adapter mapping
- `feature/toss-connector`
  - Real Toss API integration
  - Auth/session handling and adapter mapping

## Merge Order

1. `feature/master-symbol`
2. `feature/raw-ingest`
3. `feature/normalize-candle`
4. `feature/event-mapping`
5. `feature/feature-engine`
6. `feature/research-storage`
7. `feature/kiwoom-connector`
8. `feature/toss-connector`
9. `feature/realtime-shell`
10. `integration` validation
11. merge `integration` into `main`

## Done Criteria

- Each branch has a clear single responsibility
- Tests pass on the branch
- Output artifacts are visible and reproducible
- No raw data is committed unless intentionally versioned
- `main` remains stable at all times

## Working Rule

- Create work on the smallest branch that matches the unit of change
- Merge completed work into `integration`
- Merge `integration` into `main` only after cross-branch checks pass
