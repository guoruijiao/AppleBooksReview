from __future__ import annotations

import pandas as pd


SYSTEM_PROMPT = """You are a product analytics data scientist.
Use only the provided evidence records.
Do not infer facts that are not supported by the evidence.
Every substantive claim must be traceable to at least one record_id.
Return concise product-facing language."""


def format_evidence(records: pd.DataFrame, max_chars: int = 9000) -> str:
    chunks: list[str] = []
    total = 0
    for _, row in records.iterrows():
        text = str(row.get("text", ""))[:700]
        chunk = (
            f"record_id: {row.get('record_id')}\n"
            f"source_type: {row.get('source_type')}\n"
            f"rating: {row.get('rating')}\n"
            f"text: {text}\n"
        )
        if total + len(chunk) > max_chars:
            break
        chunks.append(chunk)
        total += len(chunk)
    return "\n---\n".join(chunks)


def insight_prompt(question: str, evidence: pd.DataFrame) -> str:
    return f"""Question:
{question}

Evidence records:
{format_evidence(evidence)}

Task:
Create one evidence-grounded product insight from these records. Include only record_ids that appear in the evidence."""

