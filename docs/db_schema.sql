-- KiumToss DB Schema
-- 생성일자: 2026.08.22
-- 문서버전: 2026.08.22_2
-- Principles:
-- - raw, normalized, event, feature, signal, research are separated
-- - timeframe, symbol, provider remain canonical across the system
-- - derived records must be reproducible from raw sources

CREATE TABLE symbol_master (
  symbol_id BIGSERIAL PRIMARY KEY,
  market VARCHAR(20) NOT NULL,
  exchange VARCHAR(20) NOT NULL,
  source VARCHAR(20) NOT NULL,
  source_type VARCHAR(20) NOT NULL,
  symbol VARCHAR(80) NOT NULL,
  canonical_symbol VARCHAR(80) NOT NULL,
  name VARCHAR(200),
  asset_class VARCHAR(30) NOT NULL,
  sector VARCHAR(100),
  industry VARCHAR(100),
  status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
  created_at TIMESTAMP NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
  UNIQUE (source, symbol),
  UNIQUE (canonical_symbol),
  CHECK (status IN ('ACTIVE', 'INACTIVE', 'DELISTED'))
);

CREATE TABLE raw_ingest_log (
  ingest_id BIGSERIAL PRIMARY KEY,
  source VARCHAR(20) NOT NULL,
  source_type VARCHAR(20) NOT NULL,
  endpoint VARCHAR(200),
  payload_hash VARCHAR(128),
  payload_path TEXT NOT NULL,
  request_time TIMESTAMP NOT NULL,
  received_time TIMESTAMP NOT NULL,
  processed_time TIMESTAMP NULL,
  status VARCHAR(20) NOT NULL,
  error_message TEXT NULL,
  CHECK (status IN ('PENDING', 'RECEIVED', 'PROCESSED', 'FAILED', 'SKIPPED'))
);

CREATE TABLE candle_fact (
  candle_id BIGSERIAL PRIMARY KEY,
  symbol_id BIGINT NOT NULL REFERENCES symbol_master(symbol_id),
  timeframe VARCHAR(10) NOT NULL,
  timestamp_utc TIMESTAMP NOT NULL,
  timestamp_local TIMESTAMP NULL,
  open NUMERIC(18,6) NOT NULL,
  high NUMERIC(18,6) NOT NULL,
  low NUMERIC(18,6) NOT NULL,
  close NUMERIC(18,6) NOT NULL,
  volume NUMERIC(24,6) NOT NULL DEFAULT 0,
  trade_value NUMERIC(24,6) NOT NULL DEFAULT 0,
  source VARCHAR(20) NOT NULL,
  quality_flag VARCHAR(20) NOT NULL DEFAULT 'OK',
  created_at TIMESTAMP NOT NULL DEFAULT NOW(),
  UNIQUE (symbol_id, timeframe, timestamp_utc, source),
  CHECK (open > 0),
  CHECK (high > 0),
  CHECK (low > 0),
  CHECK (close > 0),
  CHECK (high >= open),
  CHECK (high >= close),
  CHECK (low <= open),
  CHECK (low <= close),
  CHECK (volume >= 0),
  CHECK (trade_value >= 0),
  CHECK (quality_flag IN ('OK', 'ESTIMATED', 'MISSING', 'CORRECTED'))
);

CREATE TABLE event_fact (
  event_id BIGSERIAL PRIMARY KEY,
  event_type VARCHAR(50) NOT NULL,
  category VARCHAR(50) NOT NULL,
  title TEXT NOT NULL,
  body TEXT NULL,
  event_time TIMESTAMP NULL,
  published_time TIMESTAMP NULL,
  received_time TIMESTAMP NOT NULL,
  processed_time TIMESTAMP NULL,
  sentiment VARCHAR(20) NULL,
  impact_direction VARCHAR(20) NULL,
  confidence NUMERIC(5,4) NULL,
  source VARCHAR(30) NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT NOW(),
  CHECK (confidence IS NULL OR (confidence >= 0 AND confidence <= 1)),
  CHECK (sentiment IS NULL OR sentiment IN ('BULLISH', 'BEARISH', 'NEUTRAL')),
  CHECK (impact_direction IS NULL OR impact_direction IN ('UP', 'DOWN', 'BOTH', 'NONE'))
);

CREATE TABLE event_symbol_map (
  map_id BIGSERIAL PRIMARY KEY,
  event_id BIGINT NOT NULL REFERENCES event_fact(event_id),
  symbol_id BIGINT NOT NULL REFERENCES symbol_master(symbol_id),
  relation_type VARCHAR(30) NOT NULL DEFAULT 'RELATED',
  score NUMERIC(5,4) NOT NULL DEFAULT 0,
  rationale TEXT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT NOW(),
  UNIQUE (event_id, symbol_id),
  CHECK (score >= 0 AND score <= 1)
);

CREATE TABLE level_reference (
  level_id BIGSERIAL PRIMARY KEY,
  symbol_id BIGINT NOT NULL REFERENCES symbol_master(symbol_id),
  source_timeframe VARCHAR(10) NOT NULL,
  target_timeframe VARCHAR(10) NOT NULL,
  level_type VARCHAR(30) NOT NULL,
  price NUMERIC(18,6) NOT NULL,
  start_time TIMESTAMP NOT NULL,
  end_time TIMESTAMP NULL,
  strength NUMERIC(10,4) NULL,
  reason TEXT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT NOW(),
  CHECK (price > 0),
  CHECK (strength IS NULL OR strength >= 0)
);

CREATE TABLE pivot_event (
  pivot_id BIGSERIAL PRIMARY KEY,
  symbol_id BIGINT NOT NULL REFERENCES symbol_master(symbol_id),
  timeframe VARCHAR(10) NOT NULL,
  pivot_type VARCHAR(20) NOT NULL,
  pivot_price NUMERIC(18,6) NOT NULL,
  pivot_time TIMESTAMP NOT NULL,
  confirmed_at TIMESTAMP NOT NULL,
  propagated_to TEXT NULL,
  strength NUMERIC(10,4) NULL,
  created_at TIMESTAMP NOT NULL DEFAULT NOW(),
  CHECK (pivot_price > 0),
  CHECK (strength IS NULL OR strength >= 0)
);

CREATE TABLE structure_state (
  structure_id BIGSERIAL PRIMARY KEY,
  symbol_id BIGINT NOT NULL REFERENCES symbol_master(symbol_id),
  timeframe VARCHAR(10) NOT NULL,
  state VARCHAR(30) NOT NULL,
  trend_bias VARCHAR(20) NULL,
  support_price NUMERIC(18,6) NULL,
  resistance_price NUMERIC(18,6) NULL,
  box_low NUMERIC(18,6) NULL,
  box_high NUMERIC(18,6) NULL,
  valid_from TIMESTAMP NOT NULL,
  valid_to TIMESTAMP NULL,
  created_at TIMESTAMP NOT NULL DEFAULT NOW(),
  CHECK (state IN ('TREND_UP', 'TREND_DOWN', 'RANGE', 'BREAKOUT', 'BREAKDOWN', 'UNKNOWN'))
);

CREATE TABLE feature_snapshot (
  feature_id BIGSERIAL PRIMARY KEY,
  symbol_id BIGINT NOT NULL REFERENCES symbol_master(symbol_id),
  timeframe VARCHAR(10) NOT NULL,
  timestamp_utc TIMESTAMP NOT NULL,
  rsi NUMERIC(10,4) NULL,
  macd NUMERIC(18,6) NULL,
  macd_signal NUMERIC(18,6) NULL,
  vwap NUMERIC(18,6) NULL,
  atr NUMERIC(18,6) NULL,
  rs NUMERIC(10,4) NULL,
  mtf_force NUMERIC(10,4) NULL,
  volume_zscore NUMERIC(10,4) NULL,
  regime VARCHAR(30) NULL,
  feature_version VARCHAR(50) NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT NOW(),
  UNIQUE (symbol_id, timeframe, timestamp_utc, feature_version)
);

CREATE TABLE signal_snapshot (
  signal_id BIGSERIAL PRIMARY KEY,
  symbol_id BIGINT NOT NULL REFERENCES symbol_master(symbol_id),
  timeframe VARCHAR(10) NOT NULL,
  timestamp_utc TIMESTAMP NOT NULL,
  signal_type VARCHAR(30) NOT NULL,
  score NUMERIC(10,4) NOT NULL,
  decision VARCHAR(30) NOT NULL,
  reason TEXT NULL,
  signal_version VARCHAR(50) NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT NOW(),
  UNIQUE (symbol_id, timeframe, timestamp_utc, signal_version),
  CHECK (decision IN ('BUY', 'SELL', 'HOLD', 'WATCH', 'IGNORE'))
);

CREATE TABLE research_case (
  case_id BIGSERIAL PRIMARY KEY,
  symbol_id BIGINT NOT NULL REFERENCES symbol_master(symbol_id),
  case_type VARCHAR(30) NOT NULL,
  query_time TIMESTAMP NOT NULL,
  result_time TIMESTAMP NULL,
  outcome VARCHAR(30) NULL,
  mfe NUMERIC(18,6) NULL,
  mae NUMERIC(18,6) NULL,
  expectancy NUMERIC(18,6) NULL,
  notes TEXT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE improvement_log (
  log_id BIGSERIAL PRIMARY KEY,
  target_name VARCHAR(50) NOT NULL,
  before_version VARCHAR(50) NULL,
  after_version VARCHAR(50) NULL,
  reason TEXT NOT NULL,
  validation_method VARCHAR(50) NULL,
  result_summary TEXT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);
