from __future__ import annotations


RISK_POLICIES = {
    "L0": "只读动作，可自动执行",
    "L1": "草稿动作，可自动生成，需人工采纳",
    "L2": "店铺变更，必须审批",
    "L3": "资金动作，必须审批并记录负责人",
    "L4": "禁止动作，拒绝执行，只输出合规替代方案",
}


def risk_policy(level: str) -> str:
    return RISK_POLICIES.get(level, "未知风险级别，按人工复核处理")
