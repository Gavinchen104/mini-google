"""BM25 ranking over the inverted index.

EXERCISE (milestone 1): implement `bm25_score`. Everything else here is done.
The spec is in docs/exercises/m1-bm25.md and the tests are in tests/test_bm25.py.
"""

from collections import defaultdict

from mini_google.index.inverted_index import InvertedIndex
from mini_google.index.tokenizer import tokenize

K1 = 1.2
B = 0.75


def bm25_score(
    tf: int,
    df: int,
    doc_len: int,
    avg_doc_len: float,
    num_docs: int,
    k1: float = K1,
    b: float = B,
) -> float:
    """BM25 contribution of one query term to one document.

    Args:
        tf: times the term occurs in the document.
        df: number of documents containing the term.
        doc_len: document length in tokens.
        avg_doc_len: mean document length over the collection.
        num_docs: number of documents in the collection.
        k1: term-frequency saturation. Higher means repeated terms keep adding score.
        b: length normalization strength, from 0 (none) to 1 (full).

    Use the Lucene IDF, which is never negative:
        idf = ln(1 + (num_docs - df + 0.5) / (df + 0.5))
    """
    raise NotImplementedError("Milestone 1 exercise: implement BM25 term scoring")


def search(index: InvertedIndex, query: str, k: int = 10) -> list[tuple[str, float]]:
    """Return the top-k (doc_id, score) pairs for a query, best first.

    Term-at-a-time: walk each query term's postings once, accumulating scores
    per document, so only documents containing a query term are ever touched.
    Repeated query terms count once. Ties break by doc id for determinism.
    """
    if k <= 0 or index.num_docs == 0:
        return []
    scores: dict[int, float] = defaultdict(float)
    for term in set(tokenize(query)):
        postings = index.postings(term)
        df = len(postings)
        for doc_num, tf in postings.items():
            scores[doc_num] += bm25_score(
                tf=tf,
                df=df,
                doc_len=index.doc_length(doc_num),
                avg_doc_len=index.avg_doc_length,
                num_docs=index.num_docs,
            )
    ranked = sorted(scores.items(), key=lambda item: (-item[1], index.doc_id(item[0])))
    return [(index.doc_id(doc_num), score) for doc_num, score in ranked[:k]]
