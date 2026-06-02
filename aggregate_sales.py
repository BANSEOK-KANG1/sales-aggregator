#!/usr/bin/env python3
"""매출 CSV → 월별·상품별·채널별 집계 (포트폴리오)."""

import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path

CSV_PATH = Path(__file__).parent / "sample_sales.csv"
OUT_PATH = Path(__file__).parent / "report_summary.txt"


def load_rows():
    with open(CSV_PATH, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            dt = datetime.strptime(row["날짜"], "%Y-%m-%d")
            qty = int(row["수량"])
            price = int(row["단가"])
            yield {
                "month": dt.strftime("%Y-%m"),
                "product": row["상품명"],
                "channel": row["채널"],
                "qty": qty,
                "revenue": qty * price,
            }


def aggregate(rows):
    by_month = defaultdict(lambda: {"qty": 0, "revenue": 0})
    by_product = defaultdict(lambda: {"qty": 0, "revenue": 0})
    by_channel = defaultdict(lambda: {"qty": 0, "revenue": 0})

    for r in rows:
        for bucket, key in (
            (by_month, r["month"]),
            (by_product, r["product"]),
            (by_channel, r["channel"]),
        ):
            bucket[key]["qty"] += r["qty"]
            bucket[key]["revenue"] += r["revenue"]

    return by_month, by_product, by_channel


def format_section(title, data):
    lines = [f"\n=== {title} ==="]
    for key in sorted(data.keys()):
        v = data[key]
        lines.append(f"  {key}: 수량 {v['qty']:,} / 매출 {v['revenue']:,}원")
    return "\n".join(lines)


def main():
    rows = list(load_rows())
    by_month, by_product, by_channel = aggregate(rows)
    total_qty = sum(r["qty"] for r in rows)
    total_rev = sum(r["revenue"] for r in rows)

    report = [
        "모닝브루 매출 집계 리포트 (샘플)",
        f"총 수량: {total_qty:,} / 총 매출: {total_rev:,}원",
        format_section("월별", by_month),
        format_section("상품별", by_product),
        format_section("채널별", by_channel),
    ]
    text = "\n".join(report)
    OUT_PATH.write_text(text, encoding="utf-8")
    print(text)
    print(f"\n저장: {OUT_PATH}")


if __name__ == "__main__":
    main()
