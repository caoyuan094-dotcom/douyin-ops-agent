from __future__ import annotations

from typing import Mapping, Sequence

from douyin_ops_agent.domain.metrics import as_float


def _clamp(value: float, minimum: float = 0.0, maximum: float = 1.0) -> float:
    return max(minimum, min(maximum, value))


def _risk_reasons(candidate: Mapping[str, object], constraints: Mapping[str, object]) -> list:
    reasons = []
    if candidate.get("primary_channel") == "直播" and not constraints.get("store_has_livestream", False):
        reasons.append("同行主销渠道为直播且本店缺少直播能力")
    if candidate.get("requires_brand_auth") and not candidate.get("has_brand_auth"):
        reasons.append("依赖品牌信任但缺少品牌授权")
    if candidate.get("medical_claim_risk"):
        reasons.append("存在医疗或功效夸大风险")

    min_margin = as_float(constraints.get("min_gross_margin"), 0.0)
    if min_margin and as_float(candidate.get("gross_margin")) < min_margin:
        reasons.append("毛利率低于店铺底线")
    return reasons


def _score(candidate: Mapping[str, object]) -> dict:
    trend = _clamp(as_float(candidate.get("trend_growth")) / 0.6)
    margin = _clamp(as_float(candidate.get("gross_margin")) / 0.5)
    competition = 1 - _clamp(
        as_float(candidate.get("competitor_count")) / 120 * 0.55
        + as_float(candidate.get("top_concentration")) * 0.45
    )
    content = _clamp(as_float(candidate.get("content_score")))
    compliance = 1 - _clamp(as_float(candidate.get("return_risk")) * 1.5)

    weighted = {
        "trend_score": round(trend * 100, 2),
        "profit_score": round(margin * 100, 2),
        "competition_score": round(competition * 100, 2),
        "content_score": round(content * 100, 2),
        "compliance_score": round(compliance * 100, 2),
    }
    total = (
        weighted["trend_score"] * 0.25
        + weighted["profit_score"] * 0.20
        + weighted["competition_score"] * 0.20
        + weighted["content_score"] * 0.20
        + weighted["compliance_score"] * 0.15
    )
    weighted["total"] = round(total, 2)
    return weighted


def rank_candidates(
    candidates: Sequence[Mapping[str, object]],
    constraints: Mapping[str, object] | None = None,
    top_n: int = 20,
) -> dict:
    constraints = constraints or {}
    recommended = []
    blocked = []

    for candidate in candidates:
        reasons = _risk_reasons(candidate, constraints)
        scored = dict(candidate)
        scored["score_detail"] = _score(candidate)
        scored["score"] = scored["score_detail"]["total"]
        scored["evidence"] = [
            f"趋势增长 {as_float(candidate.get('trend_growth')):.0%}",
            f"毛利率 {as_float(candidate.get('gross_margin')):.0%}",
            f"内容可打性 {as_float(candidate.get('content_score')):.0%}",
        ]

        if reasons:
            scored["block_reasons"] = reasons
            blocked.append(scored)
        else:
            scored["recommendation"] = "进入上架评审"
            recommended.append(scored)

    recommended.sort(key=lambda item: item["score"], reverse=True)
    blocked.sort(key=lambda item: item["score"], reverse=True)

    return {
        "agent": "product_selection",
        "recommended": recommended[:top_n],
        "blocked": blocked,
        "scoring_weights": {
            "trend": 0.25,
            "profit": 0.20,
            "competition": 0.20,
            "content": 0.20,
            "compliance": 0.15,
        },
        "constraints": dict(constraints),
    }
