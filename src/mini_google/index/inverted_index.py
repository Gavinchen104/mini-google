"""In-memory inverted index.

Maps each term to a postings dict {doc number: term frequency}. Documents get
dense integer numbers in insertion order; the caller's string ids are kept in a
side table. This is the shape BM25 needs: term frequency per (term, doc),
document frequency per term, and document lengths.

A disk-based, compressed version with the same read interface comes later (D3).
"""

from collections import Counter

from mini_google.index.tokenizer import tokenize


class InvertedIndex:
    def __init__(self) -> None:
        self._postings: dict[str, dict[int, int]] = {}
        self._doc_ids: list[str] = []
        self._doc_lengths: list[int] = []
        self._seen: set[str] = set()
        self._total_length = 0

    def add(self, doc_id: str, text: str) -> int:
        """Index a document and return its doc number."""
        if doc_id in self._seen:
            raise ValueError(f"duplicate doc_id: {doc_id!r}")
        doc_num = len(self._doc_ids)
        tokens = tokenize(text)
        for term, tf in Counter(tokens).items():
            self._postings.setdefault(term, {})[doc_num] = tf
        self._doc_ids.append(doc_id)
        self._doc_lengths.append(len(tokens))
        self._seen.add(doc_id)
        self._total_length += len(tokens)
        return doc_num

    def postings(self, term: str) -> dict[int, int]:
        """Return {doc number: term frequency} for a term (empty if unseen)."""
        return self._postings.get(term, {})

    def doc_freq(self, term: str) -> int:
        """Number of documents that contain the term."""
        return len(self.postings(term))

    def doc_length(self, doc_num: int) -> int:
        """Number of tokens in a document."""
        return self._doc_lengths[doc_num]

    def doc_id(self, doc_num: int) -> str:
        """The caller's id for a doc number."""
        return self._doc_ids[doc_num]

    @property
    def num_docs(self) -> int:
        return len(self._doc_ids)

    @property
    def avg_doc_length(self) -> float:
        """Mean document length in tokens (0.0 for an empty index)."""
        return self._total_length / self.num_docs if self.num_docs else 0.0
