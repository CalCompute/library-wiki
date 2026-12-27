---
title: MOEVE live site model list, API of 2026-10-08 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, D, dataset, benchmark, model-registry, public-sector, bundesdruckerei]
elements: [A, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://moeve.bundesdruckerei.de/api/results/models
rehost: no
---

# MOEVE live site model list, API of 2026-10-08 (web)

## Citation

Bundesdruckerei GmbH. MÖVE leaderboard, list of models. JSON response of the site's interface, `generated_at` 2026-10-08T11:15:33Z. https://moeve.bundesdruckerei.de/api/results/models. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 MOEVE live site model list, API of 2026-10-08.json`, text copy `.cache/web/2026-12-24 MOEVE live site model list, API of 2026-10-08.md`.

## Bottom line

- The file describes the 51 language models in the MÖVE benchmark: name, organisation, licence, parameter count, context size, publication date and model card.
- 43 models have a stated parameter count and 8 have an estimated one. Eight models carry the licence "Proprietär" (proprietary), and 32 carry Apache 2.0.
- No model in the file is marked as internal.

## Background

The file has two parts: `generated_at` and `models`, an object with one record for each model, keyed by model identifier. The fields of each record are `provider`, `internal_model`, `license`, `pretty_name`, `model_family`, `total_parameters`, `active_parameters`, `parameters_are_estimated`, `quantization`, `reasoning`, `reasoning_disabled_by_default`, `organisation`, `context_size`, `publication_date`, `moe` and `model_card_url`. The energy results file uses the same identifiers: [MOEVE live site energy results, API of 2026-10-08 (web)](MOEVE%20live%20site%20energy%20results%2C%20API%20of%202026-10-08%20%28web%29.md).

## Key claims

The quotes are fields and values of the file.

- First record: `"id":"llama3.1:8b-instruct-q4_0"`, `"provider":"ollama"`, `"license":"Llama 3.1 Community"`, `"total_parameters":{"exact":8.03`, `"quantization":4`, `"organisation":"Meta"`, `"context_size":128000`, `"publication_date":"2024-07-23"`.
- Last record: `"id":"Aleph-Alpha/Kolibri-1"` with `"license":"Apache 2.0"`, `"total_parameters":{"exact":78.1`, `"reasoning":true`, `"moe":true` and `"publication_date":"2026-10-03"`.
- Counts by field `provider`: ollama 30, openai 13, azure_openai 5, anthropic 3. The file does not define the field. Open-weight models such as Mistral Small 3.1 appear under `openai`.
- Counts by licence: Apache 2.0 32, "Proprietär" 8, MIT 3, Gemma License 4, Llama Community licences 4 (versions 3.1, 3.2 twice and 3.3).
- 15 organisations: Aleph Alpha, Alibaba, Anthropic, Deepseek, Google, Huggingface, Meta, Microsoft, Mistral, Nous Research, OpenAI, OpenGPTX, Swiss AI, UTTER and VAGOSolutions. Google has 8 models, OpenAI 7, Mistral 6, Meta 4 and Alibaba 4.
- 11 models have `"reasoning":true`, and 16 have `"moe":true` (mixture of experts).
- The eight records with `"parameters_are_estimated":true` are GPT-4o, GPT-4o Mini, Claude Haiku 4 5, Claude Sonnet 4 6, Claude Opus 4 8, GPT-5.4, GPT-5.4-Mini and GPT-5.4-Nano. All eight are the models with the licence "Proprietär". GPT-4o Mini has a range of 8 to 28 (billion) rather than an exact value.
- Largest stated parameter counts: Mistral Large 3 675, DeepSeek R1 671 and Claude Opus 4 8 670 (an estimate). The smallest is Llama 3.2 1B, 1.24. The values are in billions.
- Context sizes run from 2,048 (Smollm 1.7B) to 1,050,000 (GPT-5.4).
- Quantization: 4-bit for 33 models, 8-bit for 2, no value for 16.

## Evidence and method

- The file is a registry that the site's data layer reads. Each record has a `model_card_url`; all 51 records have one.
- The file gives no source for the estimates of parameter counts of the proprietary models. The full MÖVE paper says the energy estimates for GPT-4o and GPT-4o Mini rely on EcoLogits defaults. See [MOEVE German public sector LLM benchmark, arXiv 2606.13111v1 (web)](MOEVE%20German%20public%20sector%20LLM%20benchmark%2C%20arXiv%202606.13111v1%20%28web%29.md).
- The file lists 51 models. The paper tests 39, and the [changelog](MOEVE%20live%20site%20changelog%20page%20%28web%29.md) records later additions and removals.

## Limits

- The file is the publisher's own record. A reader cannot check the parameter counts of proprietary models.
- The file holds one data error.

  > ⚠️ Contradiction: the record for Claude Haiku 4 5 gives `"publication_date":"2015-10-15"`. Its other fields name a 2026-era model, and the changelog of the site says the model entered the benchmark on 2026-06-22. The date is probably a typing error. The file gives no other date for the model.
- The file has no scores, no cost, no hardware and no California content.
- The file does not define `provider`, `internal_model` or `reasoning_disabled_by_default`.
