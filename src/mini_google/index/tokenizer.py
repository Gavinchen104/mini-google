"""Text to tokens.

Deliberately simple: lowercase, then split on anything that is not a letter or
digit. No stemming and no stopword list yet: BM25's IDF already down-weights
common words, and stemming is an ablation for later.
"""

import re

_TOKEN = re.compile(r"[^\W_]+")


def tokenize(text: str) -> list[str]:
    """Return lowercase alphanumeric tokens in order of appearance."""
    return _TOKEN.findall(text.lower())
