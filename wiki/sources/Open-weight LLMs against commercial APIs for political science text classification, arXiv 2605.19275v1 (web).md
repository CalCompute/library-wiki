---
title: Open-weight LLMs against commercial APIs for political science text classification, arXiv 2605.19275v1 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, B, benchmark, open-weight-models, local-inference, text-classification, cost, preprint, arxiv]
elements: [A, B]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2605.19275
rehost: no
---

# Open-weight LLMs against commercial APIs for political science text classification, arXiv 2605.19275v1 (web)

## Citation

Hilbig, Hanno. "Open-Weight LLMs Are Often Competitive with Commercial APIs for Political Science Text Classification." arXiv:2605.19275v1 [stat.AP], dated 2026-05-18 on its first page and posted 2026-05-19. Preprint, not peer reviewed. https://arxiv.org/pdf/2605.19275. Code and data: https://github.com/hhilbig/polsci-open-bench. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Open-weight LLMs against commercial APIs for political science text classification, arXiv 2605.19275v1.pdf`, text copy `.cache/web/2026-12-24 Open-weight LLMs against commercial APIs for political science text classification, arXiv 2605.19275v1.md`.

## Bottom line

- The paper tests five local open-weight models and four commercial API models on 34 political science text classification tasks. Local models are often close to the API models, mainly on simple tasks.
- The best local model matches or beats the best API model on 9 of 34 tasks. The average gap is 0.015 F1 in favor of the API.
- API models have their clearest edge on tasks with many labels or several outputs for each item. All five local models ran on one laptop with 32 GB of memory.

## Background

The author gives an email address at ucdavis.edu. The paper does not state the author's position or funding. The tasks come from political science papers, public replication archives and documented public datasets. They cover relevance, stance, tone, events, claims, relations, issues and topics.

The five local models run through Ollama on an Apple M2 Pro with 32 GB of unified memory. They are Gemma 4 26B, Gemma 4 31B, Qwen3 14B, Qwen3 30B-A3B and Mistral Small 24B. The four API models are gpt-5.5, gpt-5.4-nano, DeepSeek V4 Pro and Claude Sonnet 4.6. Each model sees the same items within a task. Thirty-one tasks use 500 sampled items. The paper also runs a second test with ten items in one prompt.

## Key claims

- "Local models are often competitive, especially on simpler tasks." (Abstract)
- "In a task-specific oracle comparison, local models match or exceed API performance on 9 tasks; on average, the best API model exceeds the best local model by 0.015 F1." (Abstract)
- "Claude Sonnet 4.6 has the highest observed mean F1 (0.668), followed by gpt-5.5 (0.660), Gemma 4 31B (0.648), and DeepSeek V4 Pro (0.647)." (§3.1)
- "In practice, these small average gaps are not enough to rank the models reliably." (§3.1)
- "Mean F1 falls from 0.70 to 0.57 for API model-task pairs and from 0.67 to 0.52 for local pairs as tasks move from low to high complexity." (§3.3)
- "Prompt batching reduces median runtime per item for every local model, with model-level median speedups from about 1.23× to 1.86×." (§3.5)
- "Gemma 4 26B produces unusable responses for 72% of Erlich ATI items with 10 items per prompt" (§3.5)
- "gpt-5.4-nano costs about $4 for the 16,425 predictions in the 34-task benchmark, while gpt-5.5 would cost about $71 under direct per-request pricing." (§3.6)
- "Local models avoid API charges, but the relevant cost becomes runtime, hardware availability, and energy use." (§3.6)
- "All five local models fit on a 32 GB Apple Silicon MacBook, so one laptop setup is enough hardware for the full benchmark." (§4)

## Evidence and method

The paper is a benchmark paper with its own runs. It compares nine models on 34 tasks, which gives 306 model-task results. It scores F1, accuracy and Matthews correlation coefficient (MCC). It gives 95% bootstrap confidence intervals. Each model-item pair runs once.

- Runtime for a 500-item task: about 5 minutes for Qwen3 30B-A3B, 7 minutes for Gemma 4 26B and 29 minutes for Gemma 4 31B. The API tiers took about 0.9 to 1.7 seconds for each item.
- Unusable output: 95 of 147,825 outputs (0.064%) are unusable in the one-item-at-a-time runs.
- Batching: with 10 items for each prompt, failures concentrate in specific model-task pairs. In a 10-task check with OpenAI models, gpt-5.5 returned unusable output for 68% of Halterman CCC items.
- Cost: on a 16-task subset, gpt-5.5 through the OpenAI Batch API cost an estimated $14.13 for 7,605 requests.

## Limits

- The set has five local models that fit one 32 GB laptop. The author did not tune prompts for each model.
- Each model-item pair runs once. The paper says the uncertainty checks do not capture "repeated-call variation, provider-side nondeterminism, or future API drift".
- Several tasks come from public data. The paper says it "cannot rule out training-data exposure".
- The paper tests prompt-based classification only. It says that fine-tuned local models, supervised classifiers or embedding methods "may be cheaper and more reliable" for large labeled datasets.
- The cost figures cover publicly listed prices for the OpenAI tiers. The paper gives no cost for hardware, energy or staff time for local use.
- The paper is a preprint by one author. It does not discuss public compute, public-sector use or California.
