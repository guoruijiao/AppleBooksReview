from __future__ import annotations

import json
import os

import pandas as pd

from apple_books_review_analysis.llm.prompts import SYSTEM_PROMPT, insight_prompt
from apple_books_review_analysis.llm.schemas import PRODUCT_INSIGHT_JSON_SCHEMA, ProductInsight


def extractive_fallback_insight(question: str, evidence: pd.DataFrame) -> ProductInsight:
    rows = evidence.head(5)
    evidence_items = [
        {
            "record_id": str(row["record_id"]),
            "quote_or_paraphrase": str(row.get("text", ""))[:220],
            "relevance": "high" if idx < 3 else "medium",
        }
        for idx, (_, row) in enumerate(rows.iterrows())
    ]
    return ProductInsight(
        theme=question,
        summary="Offline extractive fallback: review the retrieved evidence records to write the final insight.",
        severity="medium",
        prevalence_estimate=f"{len(evidence)} retrieved records",
        recommendation="Use the retrieved evidence to refine a product-facing recommendation.",
        confidence="low",
        caveats=["No LLM API key was configured, so this is not an abstractive model summary."],
        evidence=evidence_items,
    )


def openai_product_insight(question: str, evidence: pd.DataFrame, model: str = "gpt-4.1-mini") -> ProductInsight:
    if not os.getenv("OPENAI_API_KEY"):
        return extractive_fallback_insight(question, evidence)

    from openai import OpenAI

    client = OpenAI()
    response = client.responses.create(
        model=model,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": insight_prompt(question, evidence)},
        ],
        text={
            "format": {
                "type": "json_schema",
                "name": "product_insight",
                "schema": PRODUCT_INSIGHT_JSON_SCHEMA,
                "strict": True,
            }
        },
    )
    return ProductInsight.model_validate(json.loads(response.output_text))
