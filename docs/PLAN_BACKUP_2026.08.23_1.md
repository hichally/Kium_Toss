# MarketLab Plan Backup

- 백업일: `2026.08.23`
- 백업버전: `2026.08.23_1`

## 1. 현재 확정 사항

- 프로젝트 목표는 키움과 토스의 원천 데이터를 공통 연구용 데이터셋으로 바꾸는 것이다.
- 전체 흐름은 `raw -> normalized -> feature -> event -> research` 이다.
- 기준은 `Point-in-Time` 이며, 미래정보 누수를 막는 구조가 필요하다.
- 키움은 primary feed, 토스는 secondary feed 로 둔다.
- 원본은 절대 덮어쓰지 않고 raw 로 보존한다.

## 2. 설계 핵심

- 공통 스키마는 `market`, `asset_class`, `exchange`, `symbol`, `timestamp_utc`, `timestamp_local`, `timeframe`, `open`, `high`, `low`, `close`, `volume`, `trade_value`, `source`, `quality_flag` 이다.
- 저장은 `Parquet + 날짜 파티션` 중심으로 간다.
- 분석 엔진은 `DuckDB` 우선이다.
- 운영 원칙은 `event time`, `received time`, `processed time` 분리이다.
- 후보 종목뿐 아니라 탈락 종목과 음성 샘플도 보존한다.

## 3. 데이터 모델

- `symbol_master`
- `raw_ingest`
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

## 4. 수집기 인터페이스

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

## 5. 작업 우선순위

- P0: API 실측, 심볼 마스터, 1분봉, 일봉, raw 보존, 시간 정합성
- P1: 공시/뉴스 이벤트, feature 계산, 후보 재분석, 유사사례 검색
- P2: 실시간 영향 전파, 모의매매, 교체 후보 추천

## 6. 버전 규칙

- 기존 파일이 있으면 `_1`, `_2`, `_3` 식으로 새 파일을 만든다.
- 같은 날의 문서도 숫자를 계속 올린다.
- 대화 백업도 같은 규칙으로 누적한다.

## 7. 다음 진행 방향

- 개발 계획서 v1 완성
- DB 스키마 정리
- 폴더 구조 확정
- ETL 작업 순서 고정
- 수집기 인터페이스 구체화

