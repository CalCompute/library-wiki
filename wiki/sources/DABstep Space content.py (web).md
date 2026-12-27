---
title: DABstep Space content.py (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, adyen, hugging-face, benchmark, data-analysis, agents, leaderboard]
elements: [A]
origin: web
tier: corporate
citable: yes, attributed
url: https://huggingface.co/spaces/adyen/DABstep/raw/main/dabstep_benchmark/content.py
rehost: no
---

# DABstep Space content.py (web)

## Citation

Adyen (Hugging Face Space adyen/DABstep). `dabstep_benchmark/content.py`, the text file that holds the wording of the DABStep Leaderboard page. Publication date not stated. https://huggingface.co/spaces/adyen/DABstep/raw/main/dabstep_benchmark/content.py. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 DABstep Space content.py (web).txt`, text copy `.cache/web/2026-12-24 DABstep Space content.py (web).md`.

## Bottom line

- The file holds the title, introduction, submission rules, citation and validation notice of the DABStep Leaderboard, a public leaderboard for data analysis by AI agents.
- DABStep has about 450 questions. Each has one correct answer, and a quasi exact match scores it.
- The validation notice says the validated leaderboard is closed to new entries while DABStep-v2 is prepared. The unvalidated leaderboard stays open.

## Background

DABStep is the Data Agent Benchmark for Multi-step Reasoning. Adyen and Hugging Face host it as a Hugging Face Space. The citation block in the file lists six authors and the arXiv number 2506.23719. The file links to an Adyen report, a Hugging Face blog post, a Colab baseline notebook and the open-source baseline agent code.

The file is a Python file of text strings. It has no scores. The scores sit in a dataset that the leaderboard code reads (see the page on `leaderboard.py` from the same Space).

## Key claims

- "The benchmark is composed of ~450 data analysis questions ([Dataset Link](https://huggingface.co/datasets/adyen/data-agents-benchmark)) centered around 1 or more documents that agents will have to understand and cross reference in order to answer correctly." (INTRODUCTION_TEXT)
- "Scores are expressed as the percentage of correct answers." (SUBMISSION_TEXT)
- "Each question calls for an answer that is either a string (one or a few words), a number, or a comma separated list of strings or floats, unless specified otherwise. There is only one correct answer." (SUBMISSION_TEXT)
- "evaluation is done via quasi exact match between a model’s answer and the ground truth (up to some normalization that is tied to the “type” of the ground truth)." (SUBMISSION_TEXT)
- "All submissions are initially added to the **Unvalidated Leaderboard**. The Adyen/Hugging Face team will attempt, with the participation of the respective submission team, to validate any entries that rank within the top 10." (VALIDATION_GUIDELINES)
- "**Validation requests are closed.** With DABStep-v2 launching in the coming weeks, we are no longer accepting new validation requests." (VALIDATION_GUIDELINES)

## Evidence and method

The file is the vendor's own interface text. It states how the benchmark scores answers: one correct answer per question and a quasi exact match, with normalization by answer type. A submission is a JSON-lines file with a `task_id` and an `agent_answer` for each question, and an optional `reasoning_trace`. The file defines validation as a check that "a submission's results were achieved using a novel approach involving data analysis agents".

## Limits

- The file gives no scores, no model names and no date for the "coming weeks" of DABStep-v2.
- The file points to a scoring function at a Space named `adyen/data-agents-benchmark`. The file itself comes from the Space `adyen/DABstep`. This page did not read the scorer.
- The file gives the question count as "~450" and does not split it by difficulty. The leaderboard code (see the `leaderboard.py` page) reports "Easy" and "Hard" levels.
- The file does not mention compute capacity, public compute or California.
