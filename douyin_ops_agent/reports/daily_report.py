from __future__ import annotations

from typing import Mapping, Sequence

from douyin_ops_agent.domain.metrics import as_float, baseline, derive_rates


def _sort_rows(rows: Sequence[Mapping[str, object]]) -> list:
    return sorted((dict(row) for row in rows), key=lambda item: str(item.get("date", "")))


def _summary(row: Mapping[str, object]) -> dict:
    rates = derive_rates(row)
    return {
        "date": row.get("date"),
        "gmv": as_float(row.get("gmv")),
        "exposure": as_float(row.get("exposure")),
        "click": as_float(row.get("click")),
        "ctr": round(rates["ctr"], 4),
        "orders": int(as_float(row.get("orders", row.get("order_count")))),
        "conversion_rate": round(rates["conversion_rate"], 4),
        "refund_rate": round(as_float(row.get("refund_rate")), 4),
        "experience_score": round(as_float(row.get("experience_score")), 2),
    }


def generate_daily_report(shop_id: str, rows: Sequence[Mapping[str, object]]) -> dict:
    ordered_rows = _sort_rows(rows)
    if len(ordered_rows) < 2:
        raise ValueError("daily report requires at least 2 days of data")

    current = ordered_rows[-1]
    history = ordered_rows[:-1][-7:]
    current_summary = _summary(current)
    alerts = []

    baseline_gmv = baseline(history, "gmv")
    current_gmv = current_summary["gmv"]
    if baseline_gmv > 0 and current_gmv < baseline_gmv * 0.7:
        alerts.append(
            {
                "code": "GMV_DROP",
                "rule_id": "data_gmv_drop_001",
                "severity": "high",
                "message": "GMV 较近 7 日均值下滑超过 30%",
                "evidence": {
                    "current_gmv": round(current_gmv, 2),
                    "baseline_gmv": round(baseline_gmv, 2),
                    "drop_rate": round(1 - current_gmv / baseline_gmv, 4),
                    "date": current_summary["date"],
                },
                "action": "拆分流量、点击率、转化率、客单价和退款，优先定位最大断点。",
            }
        )

    current_score = current_summary["experience_score"]
    if current_score and current_score < 4.6:
        alerts.append(
            {
                "code": "EXPERIENCE_SCORE_RISK",
                "rule_id": "data_experience_score_001",
                "severity": "medium",
                "message": "体验分低于 4.6，存在流量和转化风险",
                "evidence": {
                    "experience_score": current_score,
                    "threshold": 4.6,
                    "date": current_summary["date"],
                },
                "action": "按物流、服务、商品品质三项拆解，先处理最低子项。",
            }
        )

    history_ctr = [derive_rates(row)["ctr"] for row in history]
    avg_ctr = sum(history_ctr) / len(history_ctr) if history_ctr else 0.0
    if avg_ctr > 0 and current_summary["ctr"] < avg_ctr * 0.75:
        alerts.append(
            {
                "code": "CTR_DROP",
                "rule_id": "data_ctr_drop_001",
                "severity": "medium",
                "message": "点击率较近 7 日均值下滑超过 25%",
                "evidence": {
                    "current_ctr": current_summary["ctr"],
                    "baseline_ctr": round(avg_ctr, 4),
                    "date": current_summary["date"],
                },
                "action": "检查主图、标题、价格带和流量来源变化，必要时调用上架合规检查。",
            }
        )

    return {
        "agent": "data_insight",
        "shop_id": shop_id,
        "summary": current_summary,
        "baselines": {
            "gmv_7d_avg": round(baseline_gmv, 2),
            "ctr_7d_avg": round(avg_ctr, 4),
        },
        "alerts": alerts,
        "evidence": {
            "source": "imported_daily_metrics",
            "rows_used": len(ordered_rows),
            "history_days": len(history),
        },
        "next_actions": [alert["action"] for alert in alerts],
    }
