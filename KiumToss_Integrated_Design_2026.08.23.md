# KiumToss Integrated Design

- 생성일: `2026.08.22`
- 문서버전: `2026.08.22_6`

## 1. 목적

키움과 토스에서 기초 원천 데이터를 받아서, 비교 가능한 공통 연구용 데이터셋을 구축한다.

이 문서의 목표는 단순 수집이 아니라 다음까지 이어지는 전체 파이프라인을 정리하는 것이다.

- raw 수집
- 정규화
- feature 생성
- event 매핑
- research 축적
- Point-in-Time 기준 비교

## 2. 핵심 설계 방향

### 2.1 원천 수집

- 키움은 국내 주식 중심의 primary feed
- 토스는 동일 종목 비교용 secondary feed
- 둘 다 원본 응답을 raw 형태로 보존
- 수집 시각과 응답 전문을 함께 저장
- 원본은 덮어쓰지 않음

### 2.2 표준화

키움과 토스의 필드명이 달라도 공통 스키마로 변환한다.

핵심 표준 키는 다음과 같다.

- `market`
- `asset_class`
- `exchange`
- `symbol`
- `timestamp_utc`
- `timestamp_local`
- `timeframe`
- `open`
- `high`
- `low`
- `close`
- `volume`
- `trade_value`
- `source`
- `quality_flag`

### 2.3 저장 계층

- raw 저장소: 원문 JSON, CSV, 응답 payload
- normalized 저장소: 공통 OHLCV
- feature 저장소: RSI, VWAP, ATR, RS, MTF Force, volume z-score
- event 저장소: 공시, 뉴스, 거시 이벤트
- research 저장소: 유사사례, 성과, MFE, MAE, 승률, 기대값

포맷은 `Parquet + 날짜 파티션`을 기본으로 한다.
분석 엔진은 `DuckDB`를 우선 사용한다.

### 2.4 운영 원칙

- 실시간과 백필을 분리
- event time, received time, processed time을 분리
- 미래정보 누수 방지
- 후보 종목만 저장하지 말고 탈락 종목과 음성 샘플도 보존
- feature 계산은 versioned
- 동일 종목도 source별 비교 가능해야 함

## 3. 데이터 모델

### 3.1 권장 테이블

- `raw_ingest`
- `symbol_master`
- `candle_1m`
- `candle_1d`
- `orderbook_snapshot`
- `trade_tick`
- `condition_scan`
- `account_position`
- `account_balance`
- `event_fact`
- `event_symbol_map`
- `impact_profile`
- `candidate_reanalysis`
- `feature_snapshot`

### 3.2 핵심 테이블 정의

#### symbol_master

- `symbol_id`
- `market`
- `exchange`
- `symbol`
- `name`
- `asset_class`
- `listed_at`
- `delisted_at`
- `status`
- `sector`
- `industry`

#### candle_1m

- `symbol_id`
- `ts_utc`
- `ts_local`
- `timeframe`
- `open`
- `high`
- `low`
- `close`
- `volume`
- `trade_value`
- `source`
- `quality_flag`
- `vendor_version`

#### event_fact

- `event_id`
- `event_type`
- `category`
- `title`
- `published_at`
- `received_at`
- `processed_at`
- `related_symbols`
- `related_sectors`
- `sentiment`
- `impact_direction`
- `confidence`

#### feature_snapshot

- `symbol_id`
- `ts_utc`
- `rsi`
- `vwap`
- `atr`
- `rs`
- `mtf_force`
- `volume_zscore`
- `regime`
- `source_version`

## 4. 파이프라인

### 4.1 전체 흐름

`ingest -> validate -> normalize -> enrich -> store -> recompute -> analyze`

### 4.2 저장 흐름

1. 키움/토스에서 원본 수집
2. raw 저장
3. 심볼, 시간, 필드 표준화
4. normalized 테이블 적재
5. feature 계산
6. event 매핑
7. 후보 재분석
8. 연구 결과 저장

### 4.3 품질 규칙

- `OK`
- `LATE`
- `DUPLICATE`
- `MISSING`
- `MISMATCH`
- `ESTIMATED`

## 5. 수집기 인터페이스

### 5.1 구조

```text
src/
  ingest/
    base.py
    kiwoom/
      client.py
      collectors.py
      adapters.py
    toss/
      client.py
      collectors.py
      adapters.py
    common/
      contracts.py
      raw_writer.py
      validator.py
```

### 5.2 역할

- `client.py`: 실제 API 호출, 인증, 세션, 재시도
- `collectors.py`: 1분봉, 일봉, 호가, 체결, 잔고, 조건검색 수집
- `adapters.py`: 키움/토스 응답을 공통 스키마로 변환
- `raw_writer.py`: 원문 응답 저장
- `validator.py`: 누락, 중복, 시간 역전, 타입 오류 검사

### 5.3 공통 계약

수집 결과는 다음 형태로 표준화한다.

```python
{
    "source": "kiwoom",
    "symbol": "005930",
    "timeframe": "1m",
    "ts_utc": "...",
    "open": 0,
    "high": 0,
    "low": 0,
    "close": 0,
    "volume": 0,
    "trade_value": 0,
    "quality_flag": "OK"
}
```

## 6. 로컬 연구 환경

### 6.1 폴더 구조

```text
MarketLab/
  data/
    raw/
      kiwoom/
      toss/
      news/
      disclosure/
    parquet/
      symbol_master/
      raw_ingest_log/
      candle_1m/
      candle_1d/
      orderbook_snapshot/
      trade_tick/
      condition_scan/
      account_position/
      account_balance/
      event_fact/
      event_symbol_map/
      feature_snapshot/
      candidate_score/
      research_case/
      execution_simulation/
    duckdb/
      marketlab.duckdb
  src/
    ingest/
    normalize/
    feature/
    event/
    research/
    utils/
  sql/
    ddl/
    views/
    marts/
  config/
  docs/
  tests/
  logs/
```

### 6.2 DuckDB + Parquet 원칙

- raw는 그대로 저장
- parquet는 파티션 저장
- duckdb는 분석용 조회 엔진
- `source`, `date`, `timeframe` 기준 분리

### 6.3 예시 파티션

```text
data/parquet/candle_1m/source=kiwoom/date=2026-08-22/part-0001.parquet
data/parquet/candle_1m/source=toss/date=2026-08-22/part-0001.parquet
data/parquet/event_fact/source=disclosure/date=2026-08-22/part-0001.parquet
```

## 7. ETL 작업 순서

1. API 실측
2. raw 저장
3. 검증
4. 표준화
5. Parquet 적재
6. DuckDB 조회 가능 상태 구성
7. feature 계산
8. event 매핑
9. candidate score 계산
10. research case 생성
11. execution simulation 기록

## 8. 초기 구현 우선순위

### P0

- API 실측
- symbol_master
- 1분봉
- 일봉
- raw 보존
- 시간 정합성

### P1

- 공시/뉴스 이벤트
- feature 계산
- 후보 재분석
- 유사사례 검색

### P2

- 실시간 영향 전파
- 모의매매
- 교체 후보 추천

## 9. 현재 합의된 진행 규칙

- `ㄳ`, `다음`, `계속`, `ㅛ`, `y`는 계속 진행으로 본다
- 가능한 한 멈추지 않고 큰 흐름으로 이어간다
- 정말 필요한 경우만 짧게 확인한다
- 사용자는 한 번에 크게 설계하고, 세부는 단계적으로 받는 방식을 선호한다

## 10. 한 줄 요약

키움과 토스의 원천 데이터를 `raw -> normalized -> feature -> event -> research` 파이프라인으로 바꾸고, Point-in-Time 기준으로 비교 가능한 연구용 데이터셋을 만든다.
