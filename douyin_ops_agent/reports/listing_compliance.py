from __future__ import annotations

from typing import Mapping

from douyin_ops_agent.domain.rules import RuleHit, find_forbidden_words, serialize_hits


ALLOWED_MAIN_IMAGE_SIZES = {(800, 800), (750, 1000)}


def _compact_title(parts: list, max_len: int) -> str:
    title = "".join(part for part in parts if part)
    return title[:max_len]


def _title_suggestions(draft: Mapping[str, object]) -> list:
    brand = str(draft.get("brand", ""))
    product_name = str(draft.get("product_name", ""))
    selling_points = [str(item) for item in draft.get("selling_points", [])]
    long_tail = [str(item) for item in draft.get("long_tail_keywords", [])]

    variants = [
        [brand, product_name, selling_points[0] if selling_points else "", long_tail[0] if long_tail else ""],
        [brand, selling_points[0] if selling_points else "", product_name, long_tail[-1] if long_tail else ""],
        [brand, product_name, "家用", selling_points[1] if len(selling_points) > 1 else ""],
    ]
    unique = []
    for parts in variants:
        title = _compact_title(parts, 30)
        if title and title not in unique:
            unique.append(title)
    return unique


def _guide_title_suggestions(draft: Mapping[str, object]) -> list:
    product_name = str(draft.get("product_name", ""))
    selling_points = [str(item) for item in draft.get("selling_points", [])]
    variants = [
        product_name,
        f"{selling_points[0]}{product_name}" if selling_points else product_name,
        f"{selling_points[1]}{product_name}" if len(selling_points) > 1 else product_name,
    ]
    unique = []
    for title in variants:
        short = title[:12]
        if short and short not in unique:
            unique.append(short)
    return unique


def _image_hits(images: list) -> list:
    hits = []
    for image in images:
        kind = image.get("kind")
        width = int(image.get("width", 0))
        height = int(image.get("height", 0))
        product_ratio = float(image.get("product_ratio", 0.0))
        if kind == "main" and (width, height) not in ALLOWED_MAIN_IMAGE_SIZES:
            hits.append(
                RuleHit(
                    code="MAIN_IMAGE_SIZE",
                    rule_id="listing_main_image_001",
                    severity="medium",
                    message="主图尺寸必须为 800x800 或 750x1000",
                    evidence={"width": width, "height": height, "allowed": ["800x800", "750x1000"]},
                )
            )
        if kind == "white" and product_ratio < 0.8:
            hits.append(
                RuleHit(
                    code="WHITE_IMAGE_RATIO",
                    rule_id="listing_white_image_001",
                    severity="medium",
                    message="白底图产品占比必须不低于 80%",
                    evidence={"product_ratio": product_ratio, "threshold": 0.8},
                )
            )
    return hits


def _sku_copy(draft: Mapping[str, object]) -> list:
    selling_points = [str(item) for item in draft.get("selling_points", [])]
    core = selling_points[0] if selling_points else "清晰规格"
    copies = []
    for sku in draft.get("sku_options", []):
        name = str(sku.get("name", "标准款"))
        gift = sku.get("gift")
        mechanism = sku.get("mechanism")
        parts = [f"核心卖点：{core}", f"规格：{name}"]
        if gift:
            parts.append(f"赠品：{gift}")
        if mechanism:
            parts.append(f"机制：{mechanism}")
        copies.append(" | ".join(parts))
    return copies


def check_listing(draft: Mapping[str, object]) -> dict:
    text_to_check = " ".join(
        [
            str(draft.get("title", "")),
            str(draft.get("guide_title", "")),
            " ".join(str(item) for item in draft.get("selling_points", [])),
        ]
    )
    hits = []
    hits.extend(find_forbidden_words(text_to_check))
    hits.extend(_image_hits(list(draft.get("images", []))))

    high_risk = any(hit.severity == "high" for hit in hits)
    return {
        "agent": "listing_compliance",
        "risk_level": "L1",
        "requires_manual_review": bool(hits) or high_risk,
        "violations": serialize_hits(hits),
        "title_suggestions": _title_suggestions(draft),
        "guide_title_suggestions": _guide_title_suggestions(draft),
        "sku_copy": _sku_copy(draft),
        "manual_review_items": [
            "图片最终确认",
            "商品属性真实性核对",
            "高风险表达替换",
        ]
        if hits
        else ["商品属性真实性核对"],
    }
