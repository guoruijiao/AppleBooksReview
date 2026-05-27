from __future__ import annotations

import os
from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import normalize


@dataclass(frozen=True)
class EmbeddingResult:
    embeddings: np.ndarray
    method: str
    model: str
    vectorizer: TfidfVectorizer | None = None
    reducer: TruncatedSVD | None = None


def offline_tfidf_svd_embeddings(
    texts: pd.Series,
    n_components: int = 128,
    random_state: int = 42,
) -> EmbeddingResult:
    """Create deterministic local semantic vectors as an offline fallback."""
    vectorizer = TfidfVectorizer(
        min_df=2,
        max_df=0.9,
        ngram_range=(1, 2),
        stop_words="english",
        sublinear_tf=True,
    )
    matrix = vectorizer.fit_transform(texts.fillna("").astype(str))
    max_components = max(2, min(n_components, matrix.shape[0] - 1, matrix.shape[1] - 1))
    svd = TruncatedSVD(n_components=max_components, random_state=random_state)
    embeddings = normalize(svd.fit_transform(matrix))
    return EmbeddingResult(
        embeddings=embeddings,
        method="offline_tfidf_svd",
        model=f"tfidf_svd_{max_components}",
        vectorizer=vectorizer,
        reducer=svd,
    )


def openai_embeddings(
    texts: pd.Series,
    model: str = "text-embedding-3-small",
    batch_size: int = 100,
) -> EmbeddingResult:
    """Generate OpenAI embeddings when OPENAI_API_KEY is configured."""
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("OPENAI_API_KEY is not set.")

    from openai import OpenAI

    client = OpenAI()
    vectors: list[list[float]] = []
    clean_texts = texts.fillna("").astype(str).tolist()
    for start in range(0, len(clean_texts), batch_size):
        batch = clean_texts[start : start + batch_size]
        response = client.embeddings.create(model=model, input=batch)
        vectors.extend(item.embedding for item in response.data)
    embeddings = normalize(np.asarray(vectors, dtype=float))
    return EmbeddingResult(embeddings=embeddings, method="openai_api", model=model)


def build_embeddings(texts: pd.Series, prefer_openai: bool = True) -> EmbeddingResult:
    if prefer_openai and os.getenv("OPENAI_API_KEY"):
        return openai_embeddings(texts)
    return offline_tfidf_svd_embeddings(texts)


def transform_texts(texts: pd.Series, embedding_result: EmbeddingResult) -> np.ndarray:
    """Embed new texts into the same vector space as an existing EmbeddingResult."""
    if embedding_result.method == "openai_api":
        return openai_embeddings(texts, model=embedding_result.model).embeddings

    if embedding_result.vectorizer is None or embedding_result.reducer is None:
        raise ValueError("Offline embedding result is missing fitted vectorizer/reducer.")

    matrix = embedding_result.vectorizer.transform(texts.fillna("").astype(str))
    return normalize(embedding_result.reducer.transform(matrix))
