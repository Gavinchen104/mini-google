import importlib

import pytest

import mini_google

STAGES = [
    "crawler",
    "index",
    "retrieval",
    "ranking",
    "training",
    "rag",
    "agent",
    "evaluation",
    "api",
]


def test_version_is_set() -> None:
    assert mini_google.__version__ == "0.1.0"


@pytest.mark.parametrize("stage", STAGES)
def test_stage_module_imports(stage: str) -> None:
    module = importlib.import_module(f"mini_google.{stage}")
    assert module.__doc__, f"{stage} should document its responsibility"
