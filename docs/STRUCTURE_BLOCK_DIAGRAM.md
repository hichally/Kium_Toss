# KiumToss Structure Block Diagram

- 생성일자: `2026.08.22`
- 문서버전: `2026.08.22_5`
- 목적: 화면, 메뉴, 브랜치, 데이터 흐름, 판단 흐름을 하나의 구조로 정리

## 1. Core Rules

- One branch should represent one working intent.
- One window should keep one coherent context.
- Same-type information should stay together.
- Different-type information should be separated.
- `timeframe`, `symbol`, and `provider` are global standards.
- `기법` and `지표` must stay separate.

## 2. Main Tree

```text
KiumToss Main Tree
├─ Main
│  ├─ Market Summary
│  ├─ Trend Summary
│  ├─ Candidate Summary
│  └─ Prediction Summary
├─ Base Chart
│  ├─ Base Chart Window
│  ├─ Multi-Timeframe Overlay
│  ├─ Structure / Prediction View
│  └─ Pivot / Basis Candle / Trendline View
├─ Techniques
│  ├─ Traditional Techniques
│  ├─ Custom Techniques
│  ├─ Technique Combination
│  └─ Technique Validation
├─ Analysis
│  ├─ Pre-Analysis
│  ├─ Buy Reason
│  ├─ Sell Reason
│  ├─ Post-Analysis
│  └─ Improvement Log
├─ Storage
│  ├─ Ingest Status
│  ├─ Normalize Status
│  ├─ Event Store
│  ├─ Feature Store
│  └─ Validation Store
├─ Realtime
│  ├─ Decision Engine
│  ├─ Delay Policy
│  ├─ Cache Mode
│  ├─ Skip-Store Mode
│  └─ Signals / Alerts
└─ Settings
   ├─ Provider Setup
   ├─ Symbol Mapping
   ├─ Timeframe Standard
   ├─ Colors / Theme
   ├─ Storage Path
   └─ Performance Options
```

## 3. Branch Logic

### Main

- Show market state first
- Suggest the next branch
- Keep the summary lightweight

### Base Chart

- First entry for current market reading
- Expand into multi-timeframe analysis
- Open technique or analysis branches when needed

### Techniques

- Keep method logic separate from indicators
- Split traditional and custom techniques
- Validate techniques independently

### Analysis

- Capture buy reason, sell reason, and post-trade review
- Preserve the full reasoning chain
- Link each case back to the chart and signals

### Storage

- Monitor ingestion and normalization health
- Keep the pipeline stage order visible
- Store raw, derived, and validation layers separately

### Realtime

- Decide quickly
- Allow cache and skip-store options when latency matters
- Separate signal generation from alerts

### Settings

- Control provider mapping
- Control timeframe standard
- Control theme and performance options

## 4. Window Layouts

### 4.1 Main Window

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ KiumToss | Provider | Symbol | Timeframe | Delay | Feed | Status         │
├──────────────────────────────────────────────────────────────────────────┤
│ Main        │ Main Summary Surface                       │ Prediction    │
│ Base Chart   │ market trend / candidates / alerts        │ bias          │
│ Techniques   │                                         ↳  │ target zone   │
│ Analysis     │                                          │ risk note     │
│ Storage      │                                          │ signal summary│
│ Realtime     │                                          │               │
│ Settings     │                                          │               │
├──────────────────────────────────────────────────────────────────────────┤
│ Footer Log / Feed Trace / State History                                  │
└──────────────────────────────────────────────────────────────────────────┘
```

### 4.2 Base Chart Window

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ Base Chart | Provider | Symbol | Timeframe Set | Overlay On/Off          │
├──────────────────────────────────────────────────────────────────────────┤
│ Timeframe   │                      Chart Surface                         │
│ - 1t        │  multi-TF overlay, pivots, lines                          │
│ - 10t       │                                                          │
│ - 1s        │                                                          │
│ - 1m        │                                                          │
│ - 5m        │                                                          │
│ - 1h        │                                                          │
├──────────────────────────────────────────────────────────────────────────┤
│ Overlay      │  events / notes / comparisons / log trace                │
│ Control Strip│                                                          │
│ [Open] [Save]│                                                          │
│ [Tech] [Anal]│                                                          │
│ [Store] [RT] │                                                          │
└──────────────────────────────────────────────────────────────────────────┘
```

### 4.3 Techniques Window

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ Techniques | Category | Source Type | Validation Mode | Compare | History│
├──────────────────────────────────────────────────────────────────────────┤
│ Category    │ Technique Detail                            │ Conditions   │
│ - trad      │ definition / logic / usage / limits          │ - entry      │
│ - custom    │                                             │ - exit       │
│ - combo     │                                             │ - invalidation│
│ - validate  │                                             │ - score      │
├──────────────────────────────────────────────────────────────────────────┤
│ Result History / Case Notes / Improvement Link                            │
└──────────────────────────────────────────────────────────────────────────┘
```

### 4.4 Analysis Window

```text
┌──────────────────────────────────────────────────────────────────────────┐
│ Analysis | Session | Buy Reason | Sell Reason | Post Analysis | Improve  │
├──────────────────────────────────────────────────────────────────────────┤
│ Session List │ Reason Detail Panel                          │ Evidence   │
│ - pre        │ - why entered                                │ - chart ref│
│ - buy        │ - why exited                                 │ - signals  │
│ - sell       │ - what changed                               │ - events   │
│ - post       │ - what to keep / change                       │ - notes    │
├──────────────────────────────────────────────────────────────────────────┤
│ Improvement Log / Follow-up / Retest                                      │
└──────────────────────────────────────────────────────────────────────────┘
```

## 5. Control Placement

- Use top bars for navigation buttons.
- Use chart-adjacent buttons for chart-specific actions.
- Use context menus for rare actions.
- Use tabs when branches have equal priority.
- Use checkboxes only for reversible runtime options.
- Use panels for supporting detail and traceability.

## 6. UI Hierarchy

1. Main identifies the current market state.
2. Base Chart reads the current market context.
3. Techniques explain or validate the interpretation.
4. Analysis records why a decision was made.
5. Storage preserves what was collected.
6. Realtime decides now or skips storage when needed.

## 7. Document Rule

- Every markdown file includes `생성일자` and `문서버전`.
- Same-day revisions increment `_1`, `_2`, `_3`, `_4`, `_5`.
- The first lines should reveal the latest version immediately.
