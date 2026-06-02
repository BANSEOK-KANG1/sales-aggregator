# sales-aggregator

쇼핑몰·마켓 **매출 CSV**를 읽어 **월별 · 상품별 · 채널별** 수량·매출을 집계하는 Python CLI입니다.  
포트폴리오용 샘플 데이터(가상 브랜드 「모닝브루」) 포함.

## 문제

- 주문/매출이 시트에만 쌓이고 **월말에 수동 피벗**하는 시간이 김  
- 채널(스마트스토어·쿠팡)별 합계를 **매번 다시 계산**

## 해결

- 표준 CSV 한 장 → 터미널 리포트 + `report_summary.txt` 저장  
- 열 이름만 맞추면 **다른 셀러 데이터**에도 재사용 가능

## 요구 사항

- Python 3.8+ (표준 라이브러리만 사용, `pip install` 불필요)

## 사용법

```bash
git clone https://github.com/BANSEOK-KANG1/sales-aggregator.git
cd sales-aggregator
python3 aggregate_sales.py
```

## 입력 형식 (`sample_sales.csv`)

| 열 | 예시 |
|----|------|
| 날짜 | 2026-05-01 |
| 상품명 | 모닝브루 원두 500g |
| 수량 | 3 |
| 단가 | 24900 |
| 채널 | 스마트스토어 |

## 출력 예시

```
모닝브루 매출 집계 리포트 (샘플)
총 수량: 49 / 총 매출: 1,119,100원

=== 월별 ===
  2026-05: 수량 49 / 매출 1,119,100원

=== 상품별 ===
  모닝브루 원두 500g: 수량 18 / 매출 448,200원
  ...

=== 채널별 ===
  스마트스토어: 수량 26 / 매출 662,400원
  쿠팡: 수량 23 / 매출 456,700원
```

전체 샘플: [docs/sample-report.txt](docs/sample-report.txt)

## 구조

```
aggregate_sales.py   # 집계 로직
sample_sales.csv     # 데모 데이터
report_summary.txt   # 실행 시 생성 (git 제외)
```

## 이력서용 한 줄

> Python으로 이커머스 매출 CSV 월별·상품별·채널별 집계 CLI 구현 (GitHub)

## 라이선스

MIT — 포트폴리오·학습용 자유 사용

## 작성

강반석 · 포트폴리오 프로젝트 (2026)
