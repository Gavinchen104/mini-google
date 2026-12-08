import pytest

from mini_google.index.inverted_index import InvertedIndex


@pytest.fixture
def index() -> InvertedIndex:
    idx = InvertedIndex()
    idx.add("a", "the cat sat on the mat")
    idx.add("b", "the dog sat")
    idx.add("c", "cats and dogs")
    return idx


def test_postings_hold_term_frequencies(index: InvertedIndex) -> None:
    assert index.postings("the") == {0: 2, 1: 1}
    assert index.postings("sat") == {0: 1, 1: 1}


def test_unknown_term_has_empty_postings(index: InvertedIndex) -> None:
    assert index.postings("zebra") == {}
    assert index.doc_freq("zebra") == 0


def test_doc_freq_counts_documents_not_occurrences(index: InvertedIndex) -> None:
    assert index.doc_freq("the") == 2


def test_lengths_and_average(index: InvertedIndex) -> None:
    assert [index.doc_length(i) for i in range(3)] == [6, 3, 3]
    assert index.num_docs == 3
    assert index.avg_doc_length == pytest.approx(4.0)


def test_doc_numbers_map_back_to_ids(index: InvertedIndex) -> None:
    assert [index.doc_id(i) for i in range(3)] == ["a", "b", "c"]


def test_duplicate_doc_id_is_rejected(index: InvertedIndex) -> None:
    with pytest.raises(ValueError, match="duplicate"):
        index.add("a", "again")


def test_empty_index() -> None:
    idx = InvertedIndex()
    assert idx.num_docs == 0
    assert idx.avg_doc_length == 0.0


def test_empty_document_counts_toward_average() -> None:
    idx = InvertedIndex()
    idx.add("x", "one two")
    idx.add("y", "")
    assert idx.avg_doc_length == pytest.approx(1.0)
