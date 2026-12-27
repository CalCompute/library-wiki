---
title: Vals AI CaseLaw v2 leaderboard 2026-05-04 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, D, vals-ai, benchmark, legal-ai, canada]
elements: [A, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://www.vals.ai/benchmarks/case_law_v2
rehost: no
---

# Vals AI CaseLaw v2 leaderboard 2026-05-04 (web)

## Citation

Vals AI. "CaseLaw." Leaderboard page for the benchmark CaseLaw v2, updated 2026-05-04. https://www.vals.ai/benchmarks/case_law_v2. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Vals AI CaseLaw v2 leaderboard 2026-05-04.html`.

## Bottom line

- The page ranks 54 AI models on CaseLaw v2, a private question-answer test over Canadian court cases. The scores are Vals AI's own.
- On May 4, 2026, Grok 4.3 ranks first at 79.31%. GPT OSS 20B ranks last at 43.84%.
- The page says no model scores above 80%.

## Background

Vals AI is a company that tests AI models and publishes the results. The page is part of its own website. It labels the benchmark "Proprietary". Vals AI built the data set with the legal technology company Jurisage. The page lists Jurisage, Together AI and Stanford CodeX as "Partners in Evaluation".

## Key claims

- "Private question-answer benchmark over Canadian court-cases." (page header)
- "As of May 4, 2026, Grok 4.3 ranks first on CaseLaw with 79.31%, followed by GPT 5.1 (73.42%) and GPT 4.1 (69.88%)." (page header)
- "Models were performing quite well (scoring almost 90%) on our CaseLaw benchmark, nearing benchmark saturation; we found that with CaseLaw v2, no model obtains above 80% accuracy." (Context)
- "In total, it contains 300 tests in our validation split, and 104 tests in our test split." (Context)
- "This benchmark was updated 11/17/25 to upgrade the evaluator model from GPT 4 Turbo, which had fallen out of date, to GPT 5.1." (Changelog)

## Evidence and method

The page is a company's benchmark snapshot. Each row of the leaderboard gives rank, model, accuracy, cost per input and output, tokens per test and latency. The page lists seven kinds of task. They include retrieving relevant cases, answering over several documents, calculations, reading tables and terms of art. 

The page gives example questions, for instance "From these X cases, which one(s) are most relevant as a precedent for Y situation?". The data set is private, so a reader cannot check the questions. A second changelog entry says the benchmark was run several times from 02/26/26 "in order to reduce error".

## Limits

- The page does not say how it scores an answer. It names the evaluator model (GPT 5.1, since 11/17/25) and gives no scoring rubric.
- The page says "300 tests in our validation split, and 104 tests in our test split". It does not say which split the leaderboard uses.
- The chart caption says "Showing latest, top & frontier models (21)". The table has 54 rows. This page reports the 54 rows.
- The table has one row with no cost and no token count (Muse Spark, rank 17).
- > ⚠️ Contradiction: the Context text says "GPT 5.1 provides the highest accuracy". The leaderboard on the same page puts Grok 4.3 first (79.31%) and GPT 5.1 second (73.42%). Both statements are on the page, which does not explain the difference.
- The benchmark covers Canadian cases only. The page does not test California or U.S. law.
- The page reports no result for a model used by a public body. It does not mention compute capacity, public compute or California.
