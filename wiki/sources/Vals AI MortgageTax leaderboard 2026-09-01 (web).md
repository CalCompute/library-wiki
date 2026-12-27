---
title: Vals AI MortgageTax leaderboard 2026-09-01 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, D, vals-ai, benchmark, document-extraction]
elements: [A, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://www.vals.ai/benchmarks/mortgage_tax
rehost: no
---

# Vals AI MortgageTax leaderboard 2026-09-01 (web)

## Citation

Vals AI. "MortgageTax." Leaderboard page, updated 2026-09-01. https://www.vals.ai/benchmarks/mortgage_tax. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Vals AI MortgageTax leaderboard 2026-09-01.html`.

## Bottom line

- The page ranks 98 AI models on MortgageTax. The test is to read mortgage tax certificates that the model receives as images. The scores are Vals AI's own.
- On September 1, 2026, Claude Opus 5 ranks first at 72.06%. Grok 2 Vision ranks last at 3.46%.
- The test set has 938 documents that Vals AI does not share.

## Background

Vals AI is a company that tests AI models. The page is part of its own website and carries the label "Proprietary". Vontive supplied the documents and the labeled questions. The page lists Vontive and Together AI as "Partners in Evaluation".

## Key claims

- "Evaluating reading and understanding tax certificates as images" (page header)
- "As of September 1, 2026, Claude Opus 5 ranks first on MortgageTax with 72.06%, followed by Claude Fable 5.1 (70.79%) and Claude Opus 4.7 (70.27%)." (page header)
- "Vontive provided both the mortgage documents and the labeled queries, which we used as a foundation for the dataset." (Dataset and Context)
- "We ask the models to extract the year, the parcel number, and the county from the tax certificate." (Dataset and Context)
- "A hold-out set that we never share externally. Only this set is used for the numbers reported on this page." (Dataset and Context, the Test set)
- "Not all models follow this format precisely, so some regex pattern matching is used to extract the final answers." (Dataset and Context)

## Evidence and method

There are two tasks. Semantic extraction asks for the tax year, the county and the parcel number. Numerical extraction asks for the annualized amount of tax due. The page prints both prompts in full. Each model answers in JSON with a reasoning field and an answer field.

The data set has 1258 documents in three sets: public validation (20), private validation (300) and test (938). The page redacts owner and property names in its example images.

## Limits

- The page does not say how it combines the two tasks into one accuracy score.
- The chart caption says "Showing latest, top & frontier models (27)". The table has 98 rows. This page reports the 98 rows.
- The page gives no state or county mix of the certificates.
- One row has no latency value (Grok 2 Vision).
- The page does not mention compute capacity, public compute or California.
