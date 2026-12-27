---
title: MOEVE live site energy results, API of 2026-10-08 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, D, dataset, benchmark, energy, sustainability, public-sector, bundesdruckerei]
elements: [A, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://moeve.bundesdruckerei.de/api/results/tasks/sustainability
rehost: no
---

# MOEVE live site energy results, API of 2026-10-08 (web)

## Citation

Bundesdruckerei GmbH. MÖVE leaderboard, energy results ("sustainability" task). JSON response of the site's interface, `generated_at` 2026-10-08T11:15:33Z. https://moeve.bundesdruckerei.de/api/results/tasks/sustainability. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 MOEVE live site energy results, API of 2026-10-08.json`, text copy `.cache/web/2026-12-24 MOEVE live site energy results, API of 2026-10-08.md`.

## Bottom line

- The file holds estimated energy use and greenhouse gas values for 51 language models, on three tasks. The values are means for each task.
- Across the 51 models, the mean energy per summarization request runs from 0.832 to 184.67 (a 222-fold range). For question answering the range is 0.216 to 26.78. For topic extraction it is 0.068 to 20.25.
- The file also gives each model a rank, with a range for 26 models that the data cannot separate.

## Background

The file is the data behind the page [MOEVE live site Nachhaltigkeit page (web)](MOEVE%20live%20site%20Nachhaltigkeit%20page%20%28web%29.md). It has four parts: `generated_at`, `summary` (51 models), `task` and `metrics` (107 definitions of metrics that cover all MÖVE criteria). The `task` part names the primary metric `overall_sustainability`. Each model in `summary` has nine scores and a `rank_uncertainty` record. The nine scores are the energy mean, the global warming potential for the German electricity mix (`gwp_de`) and the potential for the European mix (`gwp_eu`), each for the tasks summarization, question answering and topic extraction. The model identifiers match the identifiers in [MOEVE live site model list, API of 2026-10-08 (web)](MOEVE%20live%20site%20model%20list%2C%20API%20of%202026-10-08%20%28web%29.md).

## Key claims

The quotes are fields and values of the file.

- `"task":{"name":"sustainability","slug":"sustainability","primary_metric":"overall_sustainability"}`.
- First model in the file: `"model_id":"Aleph-Alpha/Kolibri-1"`, with `"metric_id":"sustainability_summarization_energy_mean","value":7.537540492021107` and `"rank_uncertainty":{"rank_low":37,"rank_high":38,"rank_median":37,"n_models":51}`.
- Highest summarization value: Claude Opus 4 8, 184.67 (`gwp_de` 123.73, `gwp_eu` 97.74). Lowest: Teuken 7B Commercial v0.4, 0.832. The median over the 51 models is 3.434.
- Highest question-answering value: Claude Opus 4 8, 26.78. Lowest: Gemma2 2B, 0.216. The median is 0.776.
- Highest topic-extraction value: DeepSeek R1, 20.25. Lowest: Gemma2 2B, 0.068. The median is 0.688.
- Ranks run from 1 (Teuken 7B Commercial v0.4) to 51 (Claude Opus 4 8). Gemma2 2B is rank 2 and Gemma2 9B is rank 3.

## Evidence and method

- The file has no unit. The page for the same data labels the energy axis "Energieverbrauch (Wh)", and the full MÖVE paper gives watt-hours per request and grams of CO₂ equivalent. The ratio of `gwp_de` to the energy mean for Claude Opus 4 8 on summarization is 0.67 and for `gwp_eu` is 0.53.
- The values for models that the paper also tested agree with the paper. DeepSeek R1 has 66.105 (summarization), 20.283 (question answering) and 20.250 (topic extraction) in the file. The paper gives 66.1, 20.3 and 20.2. See [MOEVE German public sector LLM benchmark, arXiv 2606.13111v1 (web)](MOEVE%20German%20public%20sector%20LLM%20benchmark%2C%20arXiv%202606.13111v1%20%28web%29.md).
- The three-task means of the file for Teuken 7B Commercial v0.4 and Gemma2 2B are 0.610 and 0.555 Wh. The paper gives 0.647 Wh for Teuken as the lowest overall value.

## Limits

- The values are estimates from model size and output length, as the site's page says, not measurements.
- The file does not give the score that the page shows (for example 82.2 for Teuken), or the formula for the rank. Its rank does not follow the three-task mean of Wh: Teuken is rank 1 with a mean of 0.610, and Gemma2 2B is rank 2 with a lower mean of 0.555.
- Models with undisclosed parameter counts (for example the OpenAI and Anthropic models) rest on assumptions. The model list marks those parameter counts as estimated.
- The file does not cover training energy, hardware type, data center overhead or cost. It has no California content.
- The file is the publisher's own data. A reader cannot rerun it.
