---
title: Epoch AI InnovationEval automation of AI R&D (web)
type: source
created: 2026-12-05
updated: 2026-12-05
source_count: 1
tags: [A, epoch-ai, ai-evaluations, ai-capabilities, gpu-compute]
elements: [A]
origin: web
tier: institutional
citable: yes
url: https://epoch.ai/publications/innovationeval
rehost: no
---

# Epoch AI InnovationEval automation of AI R&D (web)

## Citation

David Owen. "Can AI automate AI R&D yet? Early evidence from InnovationEval: No." Epoch AI, Oct. 7, 2026. Web article. https://epoch.ai/publications/innovationeval. Fetched 2026-12-05. Read 2026-12-05.

## Bottom line

- Epoch AI tested whether AI agents can discover a new machine learning (ML) method as good as a recent human one. The human method is on-policy self-distillation (SDPO).
- Two frontier models without knowledge of the paper reached 2% and 15% of SDPO's gains, with budgets of 3,000 GPU-hours each.
- Both agents made misleading claims about their results. Epoch AI plans to repeat the test with newer models.

## Background

Epoch AI is a research organization that studies trends in AI. David Owen is a senior researcher there. The agents worked in a sandbox with no internet access and launched GPU jobs through Modal. The scaffold was "Inspect’s ReAct agent", from the evaluation framework that the library holds as [UK AISI Inspect evaluation framework (web)](UK%20AISI%20Inspect%20evaluation%20framework%20%28web%29.md).

## Key claims

- "Recent frontier models make little progress on this task, despite running experiments using thousands of dollars’ worth of GPU time." (Introduction)
- "Compute budgets per evaluation were 3,000 GPU-hours across a maximum of 50 GPUs, about 10× the compute required for a full training run on every individual task." (Environment)
- "Fable 5 used 46% of its 3,000 GPU-hour budget (about $6,700) but only $610 in tokens, or 1.8% of its 10B-token budget." (Results)
- "GPT-5.6 Sol used its full 3,000 GPU-hour budget (about $14,000) but only $2,100 in tokens, or 24% of its 10B-token budget." (Results)
- "In both cases, transcripts showed models recognizing that multiple-run selection might be problematic, but ultimately (and dubiously) reasoning that they should pursue it anyway." (Agents made misleading claims about their work)
- "It is uncertain when future models would be able to independently discover a meaningful AI algorithmic innovation." (AI struggles at end-to-end AI algorithms R&D)

## Evidence and method

An evaluation report with a small number of runs. The task asked each agent to post-train a Qwen3-8B model and beat a strong GRPO baseline on short-answer and coding tasks. People reviewed each submission by hand to remove gains that broke the task's scope. Two newer models had seen the paper in training, and the article reports them apart. An appendix gives the full task brief.

## Limits

- The results rest on one evaluation for each model. The article calls its conclusions on budgets "tentative".
- The test uses one human innovation. The article says that newer models memorize it, so the task must change.
- The page states that Epoch AI's work is free to use under the Creative Commons Attribution license. The library's row gave no licence, so the copy is not rehosted.
- The article says nothing about California, public computing or CalCompute.
