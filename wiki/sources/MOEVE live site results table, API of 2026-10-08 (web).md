---
title: MOEVE live site results table, API of 2026-10-08 (web)
type: source
created: 2026-12-25
updated: 2026-12-25
source_count: 1
tags: [A, D, dataset, benchmark, leaderboard, public-sector, bundesdruckerei]
elements: [A, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://moeve.bundesdruckerei.de/api/results/table
rehost: no
---

# MOEVE live site results table, API of 2026-10-08 (web)

## Citation

Bundesdruckerei GmbH. MÖVE leaderboard, results table. JSON response of the site's interface, `generated_at` 2026-10-08T11:15:33Z. https://moeve.bundesdruckerei.de/api/results/table. Fetched 2026-12-24. Read 2026-12-25. Cached copy: `.cache/web/2026-12-24 MOEVE live site results table, API of 2026-10-08.json`, text copy `.cache/web/2026-12-24 MOEVE live site results table, API of 2026-10-08.md`.

## Bottom line

- The file is the leaderboard of the MÖVE benchmark: one record for each of 51 language models, with a score on seven measures, a confidence interval and a rank range on six of them.
- The seven measures are summarization, question answering, topic extraction, sustainability, hallucination, "politik_und_werte" (politics and values) and transparency. No model leads on all of them.
- It is the same 51 models as in [MOEVE live site model list, API of 2026-10-08 (web)](MOEVE%20live%20site%20model%20list%2C%20API%20of%202026-10-08%20%28web%29.md). The sustainability score matches the ranking on [MOEVE live site Nachhaltigkeit page (web)](MOEVE%20live%20site%20Nachhaltigkeit%20page%20%28web%29.md).

## Background

The file has three parts: `generated_at`, `table` and `tasks`. `table` is a list of 51 records. Each record has `model_id`, `metrics`, `uncertainty` and `rank_uncertainty`. `tasks` lists ten task names with a slug and a `primary_metric`; seven of the ten have a score in `table`. `grundgesetz`, `hallucination_legacy` and `political_parties` have `"primary_metric":null` and no score in `table`. The site is run by Bundesdruckerei GmbH. The method is in [MOEVE German public sector LLM benchmark, arXiv 2606.13111v1 (web)](MOEVE%20German%20public%20sector%20LLM%20benchmark%2C%20arXiv%202606.13111v1%20%28web%29.md).

## Key claims

The quotes are fields and values of the file.

- Date: `"generated_at":"2026-10-08T11:15:33.638250Z"`.
- First record: `"model_id":"gpt-4o-mini","metrics":{"summarization":77.01,"question_answering":69.27,"topic_extraction":63.81,"sustainability":75.3,"hallucination":85.38,"politik_und_werte":78.51,"transparency":52.38}`.
- Highest score on each measure: summarization 80.79 (gpt-5.4), question answering 72.09 (gpt-5.4-mini), topic extraction 67.08 (gemma2:9b-instruct-q4_0), sustainability 82.19 (fl0id/teuken-7b-instruct-commercial-v0.4), hallucination 92.88 (claude-sonnet-4-6), politik_und_werte 79.59 (llama-3.3-70b-instruct) and transparency 95.24 (Aleph-Alpha/Kolibri-1).
- Lowest score on each measure: summarization 46.41, question answering 47.76, topic extraction 32.75, sustainability 33.65 (claude-opus-4-8), hallucination 33.9, politik_und_werte 30.6 and transparency 40.48 (gpt-5.4, gpt-5.4-mini and gpt-5.4-nano).
- gpt-5.4: `"sustainability":41.14` and `"transparency":40.48`, with `"summarization":80.79`. The top summarization score and a low sustainability and transparency score sit in one record.
- Transparency takes 16 different values, from 40.48 to 95.24. Each is a multiple of 100/42, about 2.38.
- Each confidence interval has the fields `ci_low`, `ci_high`, `n_evaluated`, `n_ok`, `coverage`, `datasets_used`, `suppressed` and `degenerate`. For gpt-4o-mini on summarization: `"ci_low":76.6,"ci_high":77.4,"n_evaluated":3950,"n_ok":3943,"coverage":0.9982`.
- Rank ranges: for gpt-4o-mini on politik_und_werte, `"rank_low":1,"rank_high":3,"rank_median":2,"n_models":51`. For gpt-5.4 on hallucination, `"rank_low":1,"rank_high":4,"rank_median":2`.
- Coverage: the lowest is 0.8084 (`unsloth/SmolLM3-3B-128K-GGUF`, topic extraction; 1,245 of 1,540 items ok). Every interval has at least 317 items evaluated. No interval is marked `suppressed` or `degenerate`.

## Evidence and method

- The file is the data layer of the public leaderboard. Scores are on a 0 to 100 scale. The file does not define the scale or the way each measure is scored.
- Datasets named in `datasets_used` include `eurlexsum-german`, `kikc-summary`, `at-qa`, `faq-law`, `german-quad`, `kikc-topics`, `hallucination` and `wahl-o-mat`. The transparency score has no interval and no dataset.
- Every figure above comes from reading all 51 records of the file.

## Limits

- The file is the publisher's own record of its own benchmark. No outside party checked it here.
- It has no cost, hardware or California content. The data are German-language tasks.
- The file gives no energy or CO2 value. Those are in [MOEVE live site energy results, API of 2026-10-08 (web)](MOEVE%20live%20site%20energy%20results%2C%20API%20of%202026-10-08%20%28web%29.md).
- The transparency measure has no interval or rank range in the file.
