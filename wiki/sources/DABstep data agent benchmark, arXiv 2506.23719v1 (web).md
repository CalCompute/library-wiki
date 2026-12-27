---
title: DABstep data agent benchmark, arXiv 2506.23719v1 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, benchmark, evaluation-method, data-agents, data-analysis, preprint, arxiv, adyen]
elements: [A]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2506.23719
rehost: no
---

# DABstep data agent benchmark, arXiv 2506.23719v1 (web)

## Citation

Egg, Alex, Martin Iglesias Goyanes, Friso Kingma, Andreu Mora (Adyen), Leandro von Werra and Thomas Wolf (Hugging Face). "DABstep: Data Agent Benchmark for Multi-step Reasoning." arXiv:2506.23719v1 [cs.LG], 2025-06-30. Preprint, not peer reviewed. https://arxiv.org/pdf/2506.23719. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 DABstep data agent benchmark, arXiv 2506.23719v1.pdf`, text copy `.cache/web/2026-12-24 DABstep data agent benchmark, arXiv 2506.23719v1.md`.

## Bottom line

- DABstep is a benchmark of over 450 data analysis tasks from the work of Adyen, a payments company. Each task needs several steps of code and reading of documentation.
- The best baseline, o4-mini, scores 14.55% on the Hard tasks (84% of the set) and 76.39% on the Easy tasks. Costs for one full run range from $2 to $435 for the models that the paper prices.
- The test answers are not public, and a public leaderboard scores each submission.

## Background

Four authors work at Adyen. Two work at Hugging Face. The tasks come from real but anonymized internal queries at Adyen. The benchmark gives each agent a question, guidance on the answer format, context files and a difficulty tag. The context files include a payments file of over 100,000 anonymized transactions and Markdown manuals that distil payment-industry knowledge. The paper gives the data and code on Hugging Face (`huggingface.co/spaces/adyen/DABstep` and `huggingface.co/datasets/adyen/dabstep`).

The 450 tasks come from 95 core questions. The authors vary parameters such as the month or the merchant name to make more instances. There are 72 Easy tasks and 378 Hard tasks.

Scoring is automatic. An answer is a number, a string or a list. A scoring algorithm normalizes its format and compares it to the one correct answer. The library holds two files from the same project: [DABstep Space content.py (web)](DABstep%20Space%20content.py%20%28web%29.md) and [DABstep Space leaderboard.py (web)](DABstep%20Space%20leaderboard.py%20%28web%29.md).

## Key claims

- "even the best agent achieves only 14.55% accuracy on the hardest tasks." (Abstract)
- "Top-performing agents, such as o4-mini [34], at time of writing, achieve only 14.55% accuracy (Table 1)" (§1)
- "Costs per full benchmark run varied widely, highlighting the economic factors involved in deploying these agents." (§4.2)
- "Especially in the Hard split (84% of tasks), no question can be answered through a single direct execution." (§2.1)
- "agents are considerably more prone to fail when they face a task in which they need to follow rules implicitly mentioned in the context" (§4.3)
- "default to low-level constructs such as explicit for-loops" (§4.3)
- Reasoning models did poorly with the standard prompt: "some scoring near 0% initially before trying a reasoning-specific standard prompt" (§4.3).
- "It currently supports only text-based inputs and factoid-style outputs" (§5).

## Evidence and method

The paper is a benchmark paper with its own data and baseline runs. Table 1 gives accuracy and cost for 16 models, run in Q1 2025.

- Hard split: o4-mini 14.55%, Claude 3.7 Sonnet 13.76%, o3-mini 13.76%, Gemini 2.5 Pro 12.70%. Llama 3.2 1B scores 0.00%.
- Easy split: GPT 4.1 scores highest at 80.56%. Llama 3.2 1B scores 1.39%.
- Cost of a full run: from $2 (DeepSeek V3) to $435 (o1). Open models that ran locally on four Nvidia A100 GPUs show no cost.
- Setup: a ReAct-style prompt, a Python kernel, at most 10 steps for each task, and no agent framework. The authors call these baselines "a lower bound".
- Easy and Hard scores correlate at 49% across the baselines.

## Limits

- The authors work for the company whose workload the tasks come from. The tasks cover payments and fees only. The paper plans other domains, such as health care and e-commerce, for later versions.
- The test answers are not public, so a reader cannot check the ground truth. A small developer set is public.
- The paper gives a count of "over 450" tasks in the text and "450" in Table 2. It gives 72 Easy and 378 Hard tasks, which sum to 450.
- The paper gives costs from public prices in Q1 2025. They do not cover later models or price changes.
- The paper's explanation for the failure modes, the way attention captures similarity, is preliminary by its own words.
- It does not discuss compute capacity, public compute, public-sector use or California.
