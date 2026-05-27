from __future__ import annotations

import re
from collections import Counter
from math import log
from typing import Iterable

import numpy as np


TOKEN_RE = re.compile(r"[a-z0-9']+")


def tokenize(text: object) -> list[str]:
    if text is None:
        return []
    return TOKEN_RE.findall(str(text).lower())


def bm25_scores(query: str, documents: Iterable[str], k1: float = 1.5, b: float = 0.75) -> np.ndarray:
    """Compute simple BM25 scores without an external dependency."""
    docs = [tokenize(doc) for doc in documents]
    query_terms = tokenize(query)
    if not docs or not query_terms:
        return np.zeros(len(docs))

    doc_freq: Counter[str] = Counter()
    for doc in docs:
        doc_freq.update(set(doc))

    n_docs = len(docs)
    avg_len = np.mean([len(doc) for doc in docs]) or 1.0
    scores = np.zeros(n_docs)

    for idx, doc in enumerate(docs):
        term_counts = Counter(doc)
        doc_len = len(doc) or 1
        for term in query_terms:
            if term not in term_counts:
                continue
            idf = log(1 + (n_docs - doc_freq[term] + 0.5) / (doc_freq[term] + 0.5))
            tf = term_counts[term]
            denom = tf + k1 * (1 - b + b * doc_len / avg_len)
            scores[idx] += idf * (tf * (k1 + 1) / denom)
    return scores


def minmax_scale(values: np.ndarray) -> np.ndarray:
    values = np.asarray(values, dtype=float)
    if values.size == 0:
        return values
    value_min = values.min()
    value_max = values.max()
    if value_max == value_min:
        return np.zeros_like(values)
    return (values - value_min) / (value_max - value_min)

