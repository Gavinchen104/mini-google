# Design decisions

Each entry: context, options, choice, tradeoff, and how to explain it in an interview.
The full teaching version lives in the project's design-decisions doc; this file
records the short form next to the code. Add an entry whenever a real choice is made.

| # | Decision | Choice | Main tradeoff |
| --- | --- | --- | --- |
| D1 | Corpus size | ~1M web pages | Big enough that brute force is too slow; too small to show sharding |
| D2 | Language | Python; Rust hot path only if profiling demands it | Slower index ops, much faster iteration |
| D3 | Index | Own positional inverted index, Lucene-style segments | Less robust than Elasticsearch; core IR knowledge on display |
| D4 | First stage | BM25 + dense, merged with reciprocal rank fusion | Two indexes to maintain; no score calibration needed |
| D5 | Vector index | Hand-written HNSW, checked against FAISS | Memory-hungry; best recall/latency at this scale |
| D6 | Models | Bi-encoder retrieves, cross-encoder reranks top ~50 | Extra latency stage; precision where it matters |
| D7 | Training | In-batch -> BM25 hard negatives -> denoised + distilled | More training stages; each one is an ablation row |
| D8 | Learning to rank | Cross-encoder instead of LambdaMART | Less interpretable; doubles as distillation teacher |
| D9 | RAG | Structure-aware chunks, cited sentences, faithfulness check | Extra checker cost; measurable hallucination rate |
| D10 | Agent | Plain tool-calling loop, no framework | More code to write; every prompt token is a choice |
| D11 | Agent control | Step/token budgets, duplicate-query guard, compaction | May stop early on hard questions |
| D12 | Evaluation | Public benchmarks for numbers, own crawl for demo | Benchmarks differ from the live corpus |
| D13 | CI/CD | Lint, strict types, tests on every PR; image to GHCR after main is green | Slower merges; main is always deployable |
| D14 | Code review | In-repo reviewer agent, run locally and on every PR | API cost per PR; consistent, teaching-focused reviews |
| D15 | Commits | Small, single-purpose, conventional prefixes | More commits; history reads as a design log |
| D16 | BM25 IDF | Lucene form ln(1 + (N - df + 0.5)/(df + 0.5)) | Slightly different from textbook BM25; never negative, so common terms can't subtract score |
