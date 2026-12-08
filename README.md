# mini-google

A small-scale Google built from scratch: a web crawler, a compressed inverted
index, a self-trained neural retriever, a cross-encoder reranker, a cited RAG
answer layer ("AI Overview") and a multi-step search agent ("AI Mode").
Every core algorithm is hand-written; libraries are used only for plumbing,
tensors and the LLM itself.

> Status: scaffolding. Results table below fills in as each milestone lands.

## Architecture

```
            query
              |
   +----------+-----------+
   |                      |
 BM25 over            bi-encoder +
 inverted index       hand-written HNSW      stage 1: ~1M -> ~1,000
   |                      |
   +--- reciprocal rank fusion + PageRank ---+   stage 2: ~1,000 -> ~100
                      |
             cross-encoder reranker            stage 3: ~100 -> 10
                      |
         RAG answer with citations             AI Overview
                      |
     search agent loops over the whole funnel  AI Mode
```

| Package | Responsibility |
| --- | --- |
| `crawler` | Polite async crawler, URL frontier, SimHash dedup |
| `index` | Tokenizer, positional inverted index, posting-list compression |
| `retrieval` | BM25, bi-encoder, HNSW, rank fusion |
| `ranking` | PageRank, freshness, cross-encoder reranker |
| `training` | Contrastive training, hard negatives, distillation |
| `rag` | Chunking, cited generation, faithfulness check |
| `agent` | Tool-calling loop with budgets and stop rules |
| `evaluation` | MS MARCO, BEIR, HotpotQA runners and metrics |
| `api` | Search API and results page |

## Results

| Stage | Benchmark | Metric | Baseline | mini-google |
| --- | --- | --- | --- | --- |
| Retrieval | BEIR (subset) | nDCG@10 | BM25: tbd | tbd |
| Vector index | 1M vectors | Recall@10 at p95 latency | FAISS HNSW: tbd | tbd |
| RAG | NQ subset | Answer accuracy / hallucination rate | tbd | tbd |
| Agent | HotpotQA | Answer accuracy | single-shot RAG: tbd | tbd |

## Development

```bash
pip install -e ".[dev]"
ruff check . && ruff format --check . && mypy && pytest
```

- **CI** (`.github/workflows/ci.yml`): lint, strict type check and tests on every PR.
- **CD** (`.github/workflows/cd.yml`): Docker image to GHCR once CI passes on `main`.
- **Code review agent** (`.claude/agents/code-reviewer.md`): runs on every PR and
  can be run locally from Claude Code.
- Design decisions: [`docs/decisions.md`](docs/decisions.md).

## License

MIT
