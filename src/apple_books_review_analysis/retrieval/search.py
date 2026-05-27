from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

from apple_books_review_analysis.retrieval.text import bm25_scores, minmax_scale


def vector_search(query_embedding: np.ndarray, document_embeddings: np.ndarray, top_k: int = 20) -> pd.DataFrame:
    query_embedding = np.asarray(query_embedding).reshape(1, -1)
    scores = cosine_similarity(query_embedding, document_embeddings).ravel()
    top_indices = np.argsort(scores)[::-1][:top_k]
    return pd.DataFrame({"row_index": top_indices, "vector_score": scores[top_indices]})


def hybrid_search(
    query: str,
    query_embedding: np.ndarray,
    documents: pd.DataFrame,
    document_embeddings: np.ndarray,
    text_column: str = "text",
    top_k: int = 20,
    alpha: float = 0.65,
) -> pd.DataFrame:
    vector_scores = cosine_similarity(np.asarray(query_embedding).reshape(1, -1), document_embeddings).ravel()
    keyword_scores = bm25_scores(query, documents[text_column].fillna("").astype(str))
    hybrid_scores = alpha * minmax_scale(vector_scores) + (1 - alpha) * minmax_scale(keyword_scores)
    top_indices = np.argsort(hybrid_scores)[::-1][:top_k]

    results = documents.iloc[top_indices].copy()
    results["row_index"] = top_indices
    results["vector_score"] = vector_scores[top_indices]
    results["keyword_score"] = keyword_scores[top_indices]
    results["hybrid_score"] = hybrid_scores[top_indices]
    return results.sort_values("hybrid_score", ascending=False).reset_index(drop=True)


def source_balanced_hybrid_search(
    query: str,
    query_embedding: np.ndarray,
    documents: pd.DataFrame,
    document_embeddings: np.ndarray,
    text_column: str = "text",
    source_column: str = "source_type",
    source_quotas: dict[str, int] | None = None,
    overall_top_k: int = 5,
    alpha: float = 0.65,
) -> pd.DataFrame:
    """Hybrid search with per-source quotas plus an overall top-up set."""
    source_quotas = source_quotas or {"app_store_review": 10, "reddit_discussion": 10}

    scored = hybrid_search(
        query=query,
        query_embedding=query_embedding,
        documents=documents,
        document_embeddings=document_embeddings,
        text_column=text_column,
        top_k=len(documents),
        alpha=alpha,
    )

    selected_frames = []
    selected_ids: set[str] = set()

    for source, quota in source_quotas.items():
        source_matches = scored[scored[source_column].eq(source)].head(quota).copy()
        selected_frames.append(source_matches)
        selected_ids.update(source_matches["record_id"].astype(str))

    top_up = scored[~scored["record_id"].astype(str).isin(selected_ids)].head(overall_top_k).copy()
    selected_frames.append(top_up)

    if not selected_frames:
        return scored.head(overall_top_k).copy()

    results = pd.concat(selected_frames, ignore_index=True)
    results = results.drop_duplicates(subset=["record_id"])
    return results.sort_values("hybrid_score", ascending=False).reset_index(drop=True)
