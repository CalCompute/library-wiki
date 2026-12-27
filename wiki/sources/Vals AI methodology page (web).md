---
title: Vals AI methodology page (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, benchmark, evaluation-method, vals-ai]
elements: [A]
origin: web
tier: corporate
citable: yes, attributed
url: https://www.vals.ai/methodology
rehost: no
---

# Vals AI methodology page (web)

## Citation

Vals AI. "Methodology." Company web page, no date on the page (copyright 2026). https://www.vals.ai/methodology. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Vals AI methodology page.md`.

## Bottom line

- The page says how Vals AI builds and scores its AI benchmarks. It covers task design, private test sets, metrics and error bars.
- Vals AI keeps the test set private and publishes only results from it. It reports accuracy, latency and cost, with a standard error.
- The page is the company's description of its own method. It applies to the Vals AI benchmark pages in this library.

## Background

Vals AI is a company that evaluates AI models and agents. The page is a general statement for all its benchmarks. It does not describe one benchmark. Its menus list the company's indexes, benchmarks, research and a "Vals for Government" service. The page lists three references, all on arXiv: one on test-set leakage, one on contamination through synthetic data and one on error bars for evaluations.

## Key claims

- "Our benchmarks measure the capability and reliability of AI models and agents in realistic tasks." (Methodology, opening paragraph)
- "Thus, our proprietary benchmarks are evaluated on private data." (Public and Private Sets)
- "Test Set: This dataset remains private at all times, and is the only dataset used for the proprietary benchmark results we publish." (Public and Private Sets)
- "Private Validation Set: A larger, privately held dataset, which we license to companies for their own internal validation." (Public and Private Sets)
- "Error bars are computed as the standard error of the mean (SEM) over instance-level scores." (Error Bars, Single-run benchmarks)
- "These error bars capture measurement uncertainty in the benchmark itself. They do not reflect variability across prompts, seeds, deployment settings, or the stochastic nature of LLM generation." (Error Bars, Single-run benchmarks)
- "Models are called through a fixed harness that we control, so that differences in scores reflect the model rather than the scaffold." (Evaluating models, agents, and products)

## Evidence and method

- **Task types.** The page lists tool use, multiple modalities, reasoning, long context, long-horizon tasks and agentic work.
- **Data sets.** Most proprietary benchmarks have a public validation set, a private validation set and a private test set. The page says Vals AI gives "statistical evidence" that the private validation set correlates with the test set. This page does not show that evidence.
- **Metrics.** Accuracy covers "strict accuracy checks" and "rubric-based LLM-as-a-judge accuracy metrics". The other metrics are latency and cost. The page also lists tool-use statistics and notes on error types.
- **Error bars.** Single-run benchmarks use the standard error of the mean over items. Benchmarks with three runs per model use the standard error over runs. Composite benchmarks pool the component errors with weights.
- **Levels.** Vals AI tests models, agents with scaffolds, and end-user products such as legal research tools.

## Limits

- This is the company's own statement of its method. No outside party reviews it, and the page gives no audit.
- Vals AI sells evaluations and licenses its private validation sets. The page names no conflict-of-interest policy.
- The page does not give a benchmark's judge model, the human agreement rate or the sample sizes. Each benchmark page gives those, if it does.
- The error bars do not cover variation from prompts or settings, as the page says.
- The page names only three benchmarks as multiple-run ones: Terminal-Bench, Finance Agent v2 and BioMysteryBench.
- The page lists current models and benchmark names in its menus. This page does not repeat them.
