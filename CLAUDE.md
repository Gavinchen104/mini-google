# mini-google: rules for contributors and coding agents

This is a portfolio project. The owner must be able to explain every core
algorithm in an interview, so the core is hand-built and decisions are written down.

## Commits
- Small commits: one logical change each (a function plus its test, one config
  file, one workflow). If a message needs "and", split the commit.
- Conventional prefixes: feat, fix, test, docs, refactor, perf, build, ci, cd, chore.
- The body says *why*, not what.

## Hand-built vs library
- Hand-built: crawler, inverted index and compression, BM25, PageRank, HNSW,
  training loops and losses, RAG pipeline, agent loop, eval harness.
- Libraries are fine for: HTTP, numpy, PyTorch, pretrained weights, FastAPI,
  LLM API calls. Use reference libraries (rank_bm25, FAISS, ir_measures) only
  in tests to verify our own implementations.
- No agent or RAG frameworks (LangChain, LlamaIndex).

## Before pushing
```
ruff check . && ruff format --check . && mypy && pytest
```
Run the `code-reviewer` agent (`.claude/agents/code-reviewer.md`) on the diff.

## Design decisions
Every real architecture choice gets an entry in `docs/decisions.md`:
context, options, choice, tradeoff, and how to explain it in an interview.

## Data
Never commit crawls, indexes or model weights (`data/`, `indexes/`, `models/`, `runs/`).
Evaluation numbers come from public benchmarks with a fixed seed; never tune on a test split.
