"""Tests for the milestone 1 exercise. They fail until bm25_score is implemented."""

import pytest

from mini_google.index.inverted_index import InvertedIndex
from mini_google.retrieval.bm25 import bm25_score, search


class TestBm25Score:
    def test_reference_values(self) -> None:
        assert bm25_score(1, 1, 10, 10.0, 100) == pytest.approx(4.2096554, rel=1e-6)
        assert bm25_score(3, 5, 20, 10.0, 100) == pytest.approx(3.7663643, rel=1e-6)
        assert bm25_score(2, 50, 5, 10.0, 100, k1=2.0, b=0.5) == pytest.approx(1.1882523, rel=1e-6)

    def test_zero_tf_scores_zero(self) -> None:
        assert bm25_score(0, 5, 10, 10.0, 100) == 0.0

    def test_term_in_every_document_is_small_but_not_negative(self) -> None:
        score = bm25_score(1, 100, 10, 10.0, 100)
        assert 0.0 < score < 0.01

    def test_rarer_terms_score_higher(self) -> None:
        assert bm25_score(1, 2, 10, 10.0, 100) > bm25_score(1, 20, 10, 10.0, 100)

    def test_tf_increases_score_but_saturates(self) -> None:
        scores = [bm25_score(tf, 5, 10, 10.0, 100) for tf in (1, 2, 4, 8, 1000)]
        assert scores == sorted(scores)
        gains = [later - earlier for earlier, later in zip(scores, scores[1:], strict=False)]
        assert gains[0] > gains[1] > gains[2]
        # Upper bound as tf -> infinity is idf * (k1 + 1).
        assert scores[-1] < bm25_score(1, 5, 10, 10.0, 100, k1=0.0) * (1.2 + 1)

    def test_longer_documents_score_lower(self) -> None:
        assert bm25_score(2, 5, 5, 10.0, 100) > bm25_score(2, 5, 40, 10.0, 100)

    def test_b_zero_ignores_length(self) -> None:
        short = bm25_score(2, 5, 5, 10.0, 100, b=0.0)
        long = bm25_score(2, 5, 40, 10.0, 100, b=0.0)
        assert short == pytest.approx(long)

    def test_k1_zero_makes_tf_binary(self) -> None:
        once = bm25_score(1, 5, 10, 10.0, 100, k1=0.0)
        many = bm25_score(9, 5, 10, 10.0, 100, k1=0.0)
        assert once == pytest.approx(many)


@pytest.fixture
def index() -> InvertedIndex:
    idx = InvertedIndex()
    idx.add("cats", "cats are small furry animals that like to sleep")
    idx.add("dogs", "dogs are loyal animals and dogs like to play")
    idx.add("both", "cats and dogs can live together")
    idx.add("cars", "fast cars need good brakes")
    return idx


class TestSearch:
    def test_ranks_most_relevant_first(self, index: InvertedIndex) -> None:
        results = search(index, "dogs")
        assert [doc_id for doc_id, _ in results][0] == "dogs"
        assert {doc_id for doc_id, _ in results} == {"dogs", "both"}

    def test_multi_term_query_rewards_matching_both(self, index: InvertedIndex) -> None:
        assert search(index, "cats dogs")[0][0] == "both"

    def test_scores_are_positive_and_sorted(self, index: InvertedIndex) -> None:
        scores = [score for _, score in search(index, "animals like cats")]
        assert all(score > 0 for score in scores)
        assert scores == sorted(scores, reverse=True)

    def test_unknown_terms_and_empty_query_return_nothing(self, index: InvertedIndex) -> None:
        assert search(index, "zebra") == []
        assert search(index, "") == []

    def test_respects_k(self, index: InvertedIndex) -> None:
        assert len(search(index, "animals cats dogs cars", k=2)) == 2
        assert search(index, "cats", k=0) == []

    def test_empty_index(self) -> None:
        assert search(InvertedIndex(), "anything") == []
