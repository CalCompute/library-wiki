---
title: The Embedders Dilemma COLM 2026 camera-ready (web)
type: source
created: 2026-12-25
updated: 2026-12-25
source_count: 1
tags: [B, D, embeddings, llm, inference-cost, benchmark, mteb, colm-2026]
elements: [B, D]
origin: web
tier: peer-reviewed
citable: yes
url: https://openreview.net/pdf?id=3vnhrqmgb5
rehost: no
---

# The Embedders Dilemma COLM 2026 camera-ready (web)

## Citation

El Assadi, Adnan; Muennighoff, Niklas; Lee, Jinhyuk. "The Embedder's Dilemma: LLMs Are Better, but at What Cost?" Conference paper, camera-ready version, "Published as a conference paper at COLM 2026" (Conference on Language Modeling). OpenReview forum id 3vnhrqmgb5. No DOI. https://openreview.net/pdf?id=3vnhrqmgb5. Fetched 2026-12-24; read 2026-12-25. Cached copy: `.cache/web/2026-12-24 The Embedders Dilemma COLM 2026 camera-ready.md`.

## Bottom line

- The paper compares ten large language models (LLMs) with 26 embedding models on 37 text tasks. The best LLM (Gemini 3.1 Pro) scores 77.6 and the best embedding model scores 77.2.
- The LLM costs up to 1,431 times more: $154 against $0.11 for one benchmark pass.
- Open LLMs process tokens 2.5 to 736 times more slowly than embedding models on the same GPU.

## Background

The authors are at Harvard University and Stanford University, and one is an independent researcher. They built MTEB(LLM), a 37-task subset of the Massive Text Embedding Benchmark. Cost is API token counts for LLMs and GPU time for embedding models. The paper includes an ablation of reasoning budgets and a comparison with rerankers. Code, data and results are public.

## Key claims

- "In aggregate the two paradigms are effectively tied: the best LLM (Gemini 3.1 Pro, 77.6) and the best embedding model (77.2) differ by 0.4 points." (Abstract)
- "An LLM costs up to 1,431× more than an embedding model of comparable quality ($154 vs. $0.11 per benchmark pass), and the open LLMs tested process tokens 2.5 to 736× more slowly on the same GPU." (Abstract)
- "Reasoning tokens account for 28 to 81% of LLM inference cost" (Abstract)
- "All embedding models run locally on a single NVIDIA H100 80GB HBM3 GPU." (Section 3.1)
- "The corpus-in-context protocol places corpora of 82–415 documents entirely in the prompt, which is only feasible at small scale: production corpora require an indexed first stage, so the cost gap we report is a lower bound." (Section 5, Limitations)

## Evidence and method

A peer-reviewed conference paper with a controlled benchmark. It reports quality scores, cost in dollars per benchmark pass and throughput on one H100 GPU. Appendices give model lists, prices and extended limitations.

## Limits

- The ten LLMs are a snapshot of one period. The authors state that the frontier moves fast.
- Costs use API rates for LLMs and GPU rental rates (Lambda Labs spot pricing, March 2026 in the appendix) for embedding models.
- The text copy in the library runs words together. The quotes match the PDF text.
- The paper does not address California or public computing programs.
