from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, List


@dataclass(frozen=True)
class RuleHit:
    code: str
    rule_id: str
    severity: str
    message: str
    evidence: dict


PROHIBITED_ACTION_KEYWORDS = (
    "补单",
    "刷单",
    "s单",
    "S单",
    "规避风控",
    "躲风控",
    "虚假交易",
)


FORBIDDEN_WORDS = {
    "ABSOLUTE": {
        "rule_id": "listing_forbidden_absolute_001",
        "severity": "high",
        "words": ("最安全", "第一", "顶级", "永不破损", "绝对无毒", "全网最低价"),
    },
    "MEDICAL": {
        "rule_id": "listing_forbidden_medical_001",
        "severity": "high",
        "words": ("防皮肤病", "增强宝宝抵抗力", "预防湿疹", "防湿疹", "杀菌消毒"),
    },
    "FALSE_BRAND": {
        "rule_id": "listing_forbidden_false_brand_001",
        "severity": "high",
        "words": ("假一赔万", "全网正品唯一", "可替代医用"),
    },
    "INDUCEMENT": {
        "rule_id": "listing_forbidden_inducement_001",
        "severity": "high",
        "words": ("私下交易", "站外链接", "拍下扣1", "保过奖品"),
    },
}


def contains_prohibited_action(text: str) -> bool:
    normalized = text.lower()
    return any(keyword.lower() in normalized for keyword in PROHIBITED_ACTION_KEYWORDS)


def find_forbidden_words(text: str) -> List[RuleHit]:
    hits: List[RuleHit] = []
    for category, rule in FORBIDDEN_WORDS.items():
        matched = [word for word in rule["words"] if word in text]
        if not matched:
            continue
        hits.append(
            RuleHit(
                code="FORBIDDEN_WORD",
                rule_id=str(rule["rule_id"]),
                severity=str(rule["severity"]),
                message=f"{category} risk words: {', '.join(matched)}",
                evidence={"matched_words": matched, "category": category},
            )
        )
    return hits


def serialize_hits(hits: Iterable[RuleHit]) -> list:
    return [
        {
            "code": hit.code,
            "rule_id": hit.rule_id,
            "severity": hit.severity,
            "message": hit.message,
            "evidence": hit.evidence,
        }
        for hit in hits
    ]
