---
title: MOEVE German public sector LLM benchmark, arXiv 2606.13111v1 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, D, benchmark, evaluation-method, public-sector, german-language, energy, transparency, preprint, arxiv, bundesdruckerei]
elements: [A, D]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2606.13111v1
rehost: no
---

# MOEVE German public sector LLM benchmark, arXiv 2606.13111v1 (web)

## Citation

Dalerci, Camilla, Thilo Michael, Robin Schaefer and Daniel Weinland (Innovations Department, Bundesdruckerei GmbH, Berlin). "MÖVE: A Holistic LLM Benchmark for the German Public Sector." arXiv:2606.13111v1 [cs.CL], 11 June 2026. Preprint, not peer reviewed. https://arxiv.org/pdf/2606.13111v1. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 MOEVE German public sector LLM benchmark, arXiv 2606.13111v1.pdf`, text copy `.cache/web/2026-12-24 MOEVE German public sector LLM benchmark, arXiv 2606.13111v1.md`.

## Bottom line

- MÖVE (Modelle für die Öffentliche Verwaltung Evaluieren) tests 39 language models on ten German-language datasets. Three performance tasks (summarization, question answering, topic extraction) sit beside four governance criteria (hallucination, energy use, provider transparency, politics and values).
- No single model leads on every criterion. Estimated energy use per query differs by a factor of 63 between models, and the paper says model size alone predicts quality poorly.
- The paper also tests the benchmark itself: statistical precision, judge reliability, private datasets, prompt wording and the accuracy of its energy estimates.

## Background

The authors work in the Innovations Department of Bundesdruckerei GmbH. The paper says it designed MÖVE in a process with public-sector users. It names four target groups. The team held semi-structured feedback sessions with ministries and public bodies, and engaged with practitioners at more than 20 sector events. The models are mostly open-weight, so that an institution can run them on its own hardware. The paper adds selected OpenAI models for comparison, and models used in the German federal IT service provider's application KIPITZ as of April 2026.

The paper points to a public leaderboard at https://moeve.bundesdruckerei.de/. A second paper by the same authors reports first results for three of the governance criteria: [From Global Benchmarks to Local Evaluations (web)](MOEVE%20governance%20dimensions%20paper%2C%20arXiv%202608.17827v1%20%28web%29.md).

## Key claims

- "Our results show that no single model dominates across all criteria: top performers differ between tasks, and model size alone is a poor predictor of quality." (Abstract)
- "Energy consumption varies by a factor of 63 across models, ranging from 0.647 Wh per query (Teuken 7B Commercial v0.4) to 40.6 Wh (DeepSeek R1), with a median of 1.788 Wh." (§5.2.2)
- "Mistral Large 3 achieves the highest score (0.780), followed closely by GPT-4o Mini (0.770) and Phi-4 (0.770)." (§5.1.1, summarization)
- "the median ratio of measured to estimated energy is 0.9×" (§6.5). The paper compares hardware measurements with its estimates for 31 runs of four open-weight models.
- "EcoLogits energy estimates may therefore be significantly too low." (§6.5). The paper says this holds for tasks with a large imbalance between input and output length.
- "organisations that have signed the GPAI Code of Practice under the EU AI Act score only marginally higher overall than non-signatories" (§7.1)
- "Our value evaluation suggests that European models score highest on the majority of German constitutional values" (§7.1). The paper adds that this "rests on small and unbalanced regional samples".
- "MÖVE is designed as a living benchmark under active development." (§7.2)

## Evidence and method

The paper is a benchmark paper with its own data, code and public leaderboard. Its main numbers are these:

- Performance: the top summarization model scores 0.780 (Mistral Large 3). The top question-answering model scores 0.704 (Mistral Large 2.1). The top topic-extraction model scores 0.671 (Gemma2 9B), and the paper says the top seven are statistically indistinguishable.
- Hallucination: the paper uses the RAGAS faithfulness metric from the question-answering task. Scores run from 0.20 (Smollm2 1.7B) to 0.83 (Mixtral 8x22B).
- Energy: the paper estimates energy and global warming potential with the EcoLogits framework, from parameter counts and output tokens. Per-task spans are 0.832 to 66.1 Wh (summarization), 0.216 to 20.3 Wh (question answering) and 0.068 to 20.2 Wh (topic extraction). Seven reasoning models use more energy than non-reasoning models of similar size.
- Normalized score: S = 1 / (1 + log10(1 + E)), where E is energy in Wh. A higher score means lower energy.
- Transparency: 39 models from 13 providers get a score on 21 questions in seven domains, 819 answers in all, with a maximum of 42. Scores run from 18 to 38, with a mean of 26.9. Compute and energy is the least documented domain, at a mean of 11.5 percent.
- Hardware: the 31 comparison runs used NVIDIA T4 and A100 GPUs. The paper says EcoLogits assumes A100-class hardware, and measured energy on T4 runs is lower than estimated (median ratio 0.63).

## Limits

- The 39 models and their scores are a snapshot of April 2026. The live site later changed its model list: see [MOEVE live site model list, API of 2026-10-08 (web)](MOEVE%20live%20site%20model%20list%2C%20API%20of%202026-10-08%20%28web%29.md).
- Energy figures are estimates, not measurements. For GPT-4o and GPT-4o Mini the paper says the figures rest on EcoLogits assumptions about undisclosed parameter counts. EcoLogits counts output tokens only, so it may give too little energy for input-heavy tasks.
- The gold- and silverstandard datasets that the team built are private, so a reader cannot rerun them. The paper discusses their effect on rankings in its §6.3.
- The paper covers German-language tasks. It does not cover compute capacity, cost of public compute or California. It lists security, translation, social fairness, multi-turn use and agent use as future work.
- The paper is a preprint by the team that built the benchmark.
- Two papers by the same authors word one count differently. This paper says "84.6% of models providing no information on energy consumption". The [shorter paper](MOEVE%20governance%20dimensions%20paper%2C%20arXiv%202608.17827v1%20%28web%29.md) says "84.6% of models disclose no training-energy consumption". Both give 39 models.
