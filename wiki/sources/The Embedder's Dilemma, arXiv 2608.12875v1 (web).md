---
title: The Embedder's Dilemma, arXiv 2608.12875v1 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, B, benchmark, cost, throughput, embeddings, retrieval, inference-cost, preprint, arxiv]
elements: [A, B]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2608.12875
rehost: no
---

# The Embedder's Dilemma, arXiv 2608.12875v1 (web)

## Citation

El Assadi, Adnan (Harvard University), Niklas Muennighoff (Stanford University) and Jinhyuk Lee (independent researcher). "The Embedder's Dilemma: LLMs Are Better, but at What Cost?" arXiv:2608.12875v1 [cs.CL], 2026-08-13 on its first page, posted 2026-08-18. The first page says "Published as a conference paper at COLM 2026". This copy is the arXiv version, a preprint, not peer reviewed. https://arxiv.org/pdf/2608.12875. Code and data: https://github.com/embeddings-benchmark/embedders-dilemma. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 The Embedder's Dilemma, arXiv 2608.12875v1.pdf`, text copy `.cache/web/2026-12-24 The Embedder's Dilemma, arXiv 2608.12875v1.md`.

## Bottom line

- The paper compares ten large language models (LLMs) with 26 text embedding models on 37 tasks. The best LLM scores 77.6 and the best embedding model scores 77.2.
- The LLM costs up to 1,431 times as much as an embedding model of comparable quality: $154 against $0.11 for one benchmark pass. Open LLMs process tokens 2.5 to 736 times more slowly on the same GPU.
- LLMs lead on retrieval that needs reasoning. Embedding models lead on classification. Reasoning tokens are 28% to 81% of LLM inference cost.

## Background

MTEB(LLM) is a 37-task subset of the Massive Text Embedding Benchmark (MTEB). The tasks are classification, semantic textual similarity (STS), clustering, pair classification and retrieval. The ten LLMs are three Gemini 3 models (through the Gemini API) and seven open-weight models (through OpenRouter). The open models are DeepSeek-R1, DeepSeek-V4-Flash, Qwen3.6-27B, Qwen3.6-35B-A3B, GLM-4.7, Kimi-K2.6 and MiniMax-M2.7. The 26 embedding models have 118 million to 14 billion parameters and run on one NVIDIA H100 80 GB GPU. The acknowledgments thank the Laude Institute for support.

For embedding models, the cost is a rental price of $2.49 an hour for an H100 (Lambda Labs spot price, March 2026). For LLMs, it is each provider's token price (March and June 2026), with reasoning tokens at the output rate.

## Key claims

- "Reaching that parity is expensive." (Abstract)
- "An LLM costs up to 1,431× more than an embedding model of comparable quality ($154 vs. $0.11 per benchmark pass), and the open LLMs tested process tokens 2.5 to 736× more slowly on the same GPU." (Abstract)
- "Across all 36 models, the best LLM and the best embedding model are effectively tied." (§4.1)
- "Retrieval is where the paradigms separate; elsewhere the choice is about cost, not quality." (§4.2)
- "Reasoning tokens account for 28–81% of inference cost across the reasoning models." (§4.4)
- "The order-of-magnitude gap persists across all evaluated cost assumptions" (§4.4). The ratio runs from 338× (a commercial embedding API at $0.10 per million tokens) to 2,424× (an L4 GPU at $0.49 an hour).
- "Accuracy-only leaderboards obscure large cost differences between similarly scored systems." (§5)
- "the cost gap we report is a lower bound" (§5, Limitations)

## Evidence and method

The paper is a benchmark paper with its own runs, cost accounting and throughput tests. Its tables give a score for each model in each of five task categories.

- Scores and cost of one pass (Table 1): Gemini 3.1 Pro 77.6 ($154); Gemini 3 Flash 75.2 ($56); DeepSeek-V4-Flash 68.5 ($3). Embedding models: Octen-8B 77.2 ($0.11); Qwen3-E-8B 77.0 ($0.11); Jina-v5-Nano (212 million parameters) 73.9 ($0.01).
- Retrieval: Gemini 3.1 Pro scores 64.5 against 56.0 for the best embedding model. It wins five of six retrieval tasks and loses on legal statute retrieval.
- Throughput: on one H100, the two open LLMs that fit (Qwen3.6-27B and Qwen3.6-35B-A3B) process 5,400 to 5,900 tokens a second. Embedding models process 14,700 tokens a second (F2LLM-14B) to 4.3 million (mE5-small).
- Reasoning ablation: lower reasoning settings cut reasoning tokens by 54% to 96% on retrieval tasks. They preserve or improve retrieval scores for four of six models. The two Qwen models lose ground.
- Retrieve-then-rerank: an LLM reranker improves every first-stage method on the reasoning-heavy BRIGHT benchmark. On BEIR, a strong embedding first stage beats all reranked setups.

## Limits

- The set has ten LLMs from six families, "a snapshot of a fast-moving frontier". Only two open LLMs fit one H100, so the throughput comparison covers two LLMs.
- The "corpus-in-context" test puts 82 to 415 documents in the prompt. The paper says this works only at small scale.
- The cost uses spot and API prices of March to June 2026. The paper's own sensitivity range for the 1,431 times figure is 338 to 2,424 times.
- Embedding models gain from threshold tuning in pair classification. No LLM test matches this step.
- The first page says COLM 2026 published the paper. This library has not read the venue's record, so it cites the arXiv version and labels it a preprint.
- The paper does not discuss public compute, public-sector use or California.
