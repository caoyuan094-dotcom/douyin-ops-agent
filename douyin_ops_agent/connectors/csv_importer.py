from __future__ import annotations

import csv
from io import StringIO
from typing import Mapping

from douyin_ops_agent.domain.metrics import as_float


DAILY_METRIC_HEADERS = {
    "日期": "date",
    "date": "date",
    "GMV": "gmv",
    "gmv": "gmv",
    "曝光": "exposure",
    "exposure": "exposure",
    "点击": "click",
    "click": "click",
    "订单数": "orders",
    "订单": "orders",
    "order_count": "orders",
    "orders": "orders",
    "退款率": "refund_rate",
    "refund_rate": "refund_rate",
    "体验分": "experience_score",
    "experience_score": "experience_score",
}


NUMERIC_FIELDS = {"gmv", "exposure", "click", "orders", "refund_rate", "experience_score"}


def _normalize_row(row: Mapping[str, str], header_map: Mapping[str, str]) -> dict:
    normalized = {}
    for raw_key, value in row.items():
        key = header_map.get(raw_key)
        if not key:
            continue
        normalized[key] = as_float(value) if key in NUMERIC_FIELDS else value
    return normalized


def parse_daily_metrics_csv(content: str) -> list:
    reader = csv.DictReader(StringIO(content))
    if not reader.fieldnames:
        return []

    header_map = {
        header: DAILY_METRIC_HEADERS[header.strip()]
        for header in reader.fieldnames
        if header and header.strip() in DAILY_METRIC_HEADERS
    }
    rows = [_normalize_row(row, header_map) for row in reader]
    return [row for row in rows if row.get("date")]
