# Trendory Review Report

- 생성일자: `2026.08.22`
- 문서버전: `2026.08.22_1`

## 1. Architecture Summary

Trendory is organized as a local, read-only trading research and UI shell with these main layers:

- `api`: Kiwoom REST client and related error handling
- `gateway32`: 32-bit Kiwoom OpenAPI+ gateway process and IPC/service layer
- `data`: immutable raw archive storage and archive indexing
- `indicators`: technical indicator calculations
- `screening`: signal generation and scan logic
- `strategies`: strategy rules built on top of indicators
- `backtest`: look-ahead-safe backtesting and result storage
- `ui`: desktop dashboards and chart launchers
- `market` / `news` / `portfolio` / `risk`: domain helpers and analysis support

The strongest design choice is the separation between:

- raw archive storage
- analysis / indicator computation
- screening and strategy logic
- backtesting and result persistence
- read-only UI and gateway access

That separation makes the project easier to reason about and safer to evolve.

## 2. What Is Already Good

- RAW data is treated as immutable.
- Hash manifests are used for integrity verification.
- Trading actions are intentionally excluded from the Kiwoom REST client.
- The gateway service is restricted to market-data operations.
- Backtesting is built to avoid look-ahead bias.
- A large test suite already exists and passed during review.

## 3. Improvement Report

### High Priority

1. **Encoding cleanup**
   - Several source and doc files show mojibake in the terminal.
   - The code still parses, but long-term maintenance will be painful until the files are normalized to UTF-8 and verified end to end.

2. **Runtime write permissions**
   - `compileall` attempted to create `__pycache__` and failed in the current environment.
   - This is environment-specific, but the project should have a known-safe workflow that does not depend on incidental write permissions.

3. **Documentation parity**
   - Some docs appear newer than code in adjacent areas.
   - A simple module-to-doc mapping would help avoid drift between design docs and implementation.

### Medium Priority

4. **Configuration centralization**
   - Paths and runtime constants are spread across modules.
   - A single validated config object would reduce duplication and make deployments safer.

5. **Typed interfaces**
   - Several modules already use dataclasses and protocols.
   - Expanding this pattern to gateway payloads, archive records, and signal rows would reduce ambiguity.

6. **Operational observability**
   - Add more structured logs for gateway status, archive writes, and backtest runs.
   - This will make it easier to diagnose data gaps and session failures.

### Lower Priority

7. **UI modernization**
   - The desktop shell works, but the presentation layer could be simplified and made more consistent.

8. **Project ergonomics**
   - Add helper commands for validation, smoke tests, and data health checks so the workflow is repeatable.

## 4. Recommended Next Improvements

1. Normalize encoding across source and docs.
2. Add a single config registry for paths, runtime flags, and versioning.
3. Tighten gateway payload typing and validation.
4. Expand structured logs around raw archive creation and backtest execution.
5. Add a small diagnostic command set for environment and data checks.

## 5. Bottom Line

Trendory is a solid example project: the architecture is sensible, the safety boundaries are strong, and the test coverage is already doing useful work.

The main future investment should be maintainability:

- encoding cleanup
- config consolidation
- stronger typed interfaces
- better diagnostics

That makes it a good reference project, but not the next thing to spend implementation time on right now.
