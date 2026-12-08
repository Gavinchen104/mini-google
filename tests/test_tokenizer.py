from mini_google.index.tokenizer import tokenize


def test_lowercases_and_splits_on_punctuation() -> None:
    assert tokenize("Hello, World! It's 2026.") == ["hello", "world", "it", "s", "2026"]


def test_underscores_and_symbols_are_separators() -> None:
    assert tokenize("snake_case + C++") == ["snake", "case", "c"]


def test_keeps_non_ascii_letters() -> None:
    assert tokenize("Café Zürich") == ["café", "zürich"]


def test_empty_and_whitespace_only() -> None:
    assert tokenize("") == []
    assert tokenize("   \n\t ") == []
