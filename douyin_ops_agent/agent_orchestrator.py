from __future__ import annotations

from typing import Mapping

from douyin_ops_agent.domain.approvals import risk_policy
from douyin_ops_agent.domain.rules import contains_prohibited_action
from douyin_ops_agent.reports.daily_report import generate_daily_report
from douyin_ops_agent.reports.listing_compliance import check_listing
from douyin_ops_agent.reports.product_selection import rank_candidates


class Orchestrator:
    """Lightweight MVP router for the first three workflows."""

    def handle(self, user_text: str, payload: Mapping[str, object] | None = None) -> dict:
        payload = payload or {}
        if contains_prohibited_action(user_text):
            return {
                "status": "rejected",
                "risk_level": "L4",
                "policy": risk_policy("L4"),
                "message": "该请求涉及平台禁止或高风险动作。系统不执行补单/刷单/规避风控，只能提供合规冷启动方案。",
                "alternatives": ["短视频种草", "千川小预算测试", "达人分销", "店铺券", "平台活动"],
            }

        agent = self._route(user_text)
        if agent == "data_insight":
            output = generate_daily_report(
                str(payload.get("shop_id", "default-shop")),
                payload.get("rows", []),
            )
        elif agent == "product_selection":
            output = rank_candidates(
                payload.get("candidates", []),
                payload.get("constraints", {}),
                int(payload.get("top_n", 20)),
            )
        elif agent == "listing_compliance":
            output = check_listing(payload.get("draft", {}))
        else:
            return {
                "status": "needs_clarification",
                "agent": "orchestrator",
                "message": "暂时只能处理数据洞察、选品、商品上架合规三类 MVP 请求。",
            }

        return {
            "status": "ok",
            "agent": agent,
            "output": output,
        }

    @staticmethod
    def _route(user_text: str) -> str:
        if any(keyword in user_text for keyword in ("日报", "GMV", "掉量", "下滑", "经营诊断")):
            return "data_insight"
        if any(keyword in user_text for keyword in ("选品", "候选品", "品类", "找品")):
            return "product_selection"
        if any(keyword in user_text for keyword in ("上架", "标题", "主图", "SKU", "违规", "草稿")):
            return "listing_compliance"
        return "unknown"
