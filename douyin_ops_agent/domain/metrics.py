from __future__ import annotations

from statistics import mean
from typing import Iterable, Mapping, Sequence


def as_float(value: object, default: float = 0.0) -> float:
    if value in (None, ""):
        return default
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def safe_divide(numerator: float, denominator: float) -> float:
    if denominator == 0:
        return 0.0
    return numerator / denominator


def average(values: Iterable[float]) -> float:
    numbers = [float(value) for value in values]
    if not numbers:
        return 0.0
    return mean(numbers)


def baseline(rows: Sequence[Mapping[str, object]], key: str) -> float:
    return average(as_float(row.get(key)) for row in rows)


def derive_rates(row: Mapping[str, object]) -> dict:
    exposure = as_float(row.get("exposure"))
    click = as_float(row.get("click"))
    orders = as_float(row.get("orders", row.get("order_count")))

    return {
        "ctr": as_float(row.get("ctr"), safe_divide(click, exposure)),
        "conversion_rate": as_float(
            row.get("conversion_rate"),
            safe_divide(orders, click),
        ),
    }
