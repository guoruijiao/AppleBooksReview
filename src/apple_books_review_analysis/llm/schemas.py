from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


PRODUCT_INSIGHT_JSON_SCHEMA: dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "required": [
        "theme",
        "summary",
        "severity",
        "prevalence_estimate",
        "recommendation",
        "confidence",
        "caveats",
        "evidence",
    ],
    "properties": {
        "theme": {"type": "string"},
        "summary": {"type": "string"},
        "severity": {"type": "string", "enum": ["high", "medium", "low"]},
        "prevalence_estimate": {"type": "string"},
        "recommendation": {"type": "string"},
        "confidence": {"type": "string", "enum": ["high", "medium", "low"]},
        "caveats": {"type": "array", "items": {"type": "string"}},
        "evidence": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": ["record_id", "quote_or_paraphrase", "relevance"],
                "properties": {
                    "record_id": {"type": "string"},
                    "quote_or_paraphrase": {"type": "string"},
                    "relevance": {"type": "string", "enum": ["high", "medium", "low"]},
                },
            },
        },
    },
}


@dataclass
class EvidenceItem:
    record_id: str
    quote_or_paraphrase: str
    relevance: str


@dataclass
class ProductInsight:
    theme: str
    summary: str
    severity: str
    prevalence_estimate: str
    recommendation: str
    confidence: str
    caveats: list[str]
    evidence: list[EvidenceItem]

    def model_dump(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def model_validate(cls, payload: dict[str, Any]) -> "ProductInsight":
        ok, error = validate_product_insight_payload(payload)
        if not ok:
            raise ValueError(error)
        return cls(
            theme=str(payload["theme"]),
            summary=str(payload["summary"]),
            severity=str(payload["severity"]),
            prevalence_estimate=str(payload["prevalence_estimate"]),
            recommendation=str(payload["recommendation"]),
            confidence=str(payload["confidence"]),
            caveats=[str(item) for item in payload["caveats"]],
            evidence=[
                EvidenceItem(
                    record_id=str(item["record_id"]),
                    quote_or_paraphrase=str(item["quote_or_paraphrase"]),
                    relevance=str(item["relevance"]),
                )
                for item in payload["evidence"]
            ],
        )


def validate_product_insight_payload(payload: dict[str, Any]) -> tuple[bool, str]:
    required = set(PRODUCT_INSIGHT_JSON_SCHEMA["required"])
    missing = sorted(required - set(payload))
    if missing:
        return False, f"Missing required fields: {missing}"

    if payload["severity"] not in {"high", "medium", "low"}:
        return False, "severity must be high, medium, or low"
    if payload["confidence"] not in {"high", "medium", "low"}:
        return False, "confidence must be high, medium, or low"
    if not isinstance(payload["caveats"], list):
        return False, "caveats must be a list"
    if not isinstance(payload["evidence"], list):
        return False, "evidence must be a list"

    for idx, item in enumerate(payload["evidence"]):
        if not isinstance(item, dict):
            return False, f"evidence[{idx}] must be an object"
        for field in ["record_id", "quote_or_paraphrase", "relevance"]:
            if field not in item:
                return False, f"evidence[{idx}] missing {field}"
        if item["relevance"] not in {"high", "medium", "low"}:
            return False, f"evidence[{idx}].relevance must be high, medium, or low"

    return True, ""
