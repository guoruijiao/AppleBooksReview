from __future__ import annotations

from apple_books_review_analysis.llm.schemas import validate_product_insight_payload


def validate_product_insight(payload: dict) -> tuple[bool, str]:
    return validate_product_insight_payload(payload)


def cited_record_ids_exist(payload: dict, allowed_record_ids: set[str]) -> tuple[bool, list[str]]:
    cited_ids = {
        str(item.get("record_id"))
        for item in payload.get("evidence", [])
        if item.get("record_id") is not None
    }
    missing = sorted(cited_ids - allowed_record_ids)
    return len(missing) == 0, missing


def has_sufficient_evidence(payload: dict, min_evidence: int = 2) -> tuple[bool, int]:
    evidence_count = len(payload.get("evidence", []))
    return evidence_count >= min_evidence, evidence_count
