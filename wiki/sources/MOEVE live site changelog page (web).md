---
title: MOEVE live site changelog page (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, D, benchmark, evaluation-method, public-sector, german-language, bundesdruckerei]
elements: [A, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://moeve.bundesdruckerei.de/neuigkeiten/22.06.2026-changelog
rehost: no
---

# MOEVE live site changelog page (web)

## Citation

Bundesdruckerei GmbH. "Changelog", page of the MÖVE leaderboard site, with entries from 2026-06-22 to 2026-10-07. In German. https://moeve.bundesdruckerei.de/neuigkeiten/22.06.2026-changelog. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 MOEVE live site changelog page.html`, text copy `.cache/web/2026-12-24 MOEVE live site changelog page.md`.

## Bottom line

- The page lists eight changes from 2026-06-22 to 2026-10-07. Models: 13 added, 2 removed. Method: a new hallucination benchmark, a revised judge and confidence intervals. Site: an interactive transparency matrix and a mobile layout.
- The page says the changes to the judge altered some scores for question answering, summarization and topic extraction.
- The benchmark is a living one: models and criteria change over time.

## Background

MÖVE is a benchmark of language models for the German public sector, run by Bundesdruckerei GmbH. The page says it records "die wichtigsten Änderungen und Erweiterungen an der MÖVE-Webseite" (the main changes and extensions to the MÖVE website). The entries are in reverse order of date.

## Key claims

- 2026-10-07, new model: "Aleph Alpha Kolibri 1" is added to the model comparison.
- 2026-09-23, confidence intervals: "Viele Werte im Modellvergleich sind jetzt mit einem Konfidenzintervall (±) versehen." Gloss: many values now carry a confidence interval. The page adds that the rank also shows a range.
- 2026-09-23, judge: "Sie unterscheidet jetzt sauberer zwischen tatsächlichen Fehlern eines Modells und Fällen, in denen die Bewertung selbst fehlgeschlagen ist." Gloss: the judge now separates real model errors from cases where the scoring itself failed. The page then says "haben sich einige Werte dadurch verändert" (some values changed as a result).
- 2026-08-11, transparency matrix: a click on a rating opens a view with the criterion, the reason for the rating and the source as a link. The page says the criterion and reason texts are "maschinell aus dem Englischen übersetzt" (machine-translated from English).
- 2026-07-07, hallucination: "Der neue Benchmark ersetzt die bisherige, einfachere Auswertung, die weiterhin abrufbar bleibt." Gloss: the new benchmark replaces the earlier, simpler evaluation, which stays available. It scores how well a model relies on supplied sources, split into answerable, unanswerable and contradictory questions.
- 2026-07-07, removed models: Mistral Large 2.1 and SauerkrautLM Phi-3 Medium.
- 2026-06-22, 12 new models: Claude Haiku 4 5, Claude Sonnet 4 6, Claude Opus 4 8, Gemma4 31b, Gemma4 E4b, Gemma4 E2b, Gemma4 26b A4b, GPT-5.4, GPT-5.4-Mini, GPT-5.4-Nano, Qwen3.6 27b and Qwen3.6 35b A3b.
- 2026-08-13: the site gets a layout for phones and tablets.

## Evidence and method

- The page is a dated list kept by the publisher. It gives no scores and no method detail.
- Counts of models: 12 added on 2026-06-22, 2 removed on 2026-07-07 and 1 added on 2026-10-07. The net change is 11.

## Limits

- The page is the publisher's own record of its own site. No outside party checks it.
- The page does not say how many models the benchmark held at each date, and it does not list the scores that changed. A reader cannot tell how far the judge change moved any score.
- The paper [MÖVE: A Holistic LLM Benchmark for the German Public Sector](MOEVE%20German%20public%20sector%20LLM%20benchmark%2C%20arXiv%202606.13111v1%20%28web%29.md) tests 39 models. The model list of 2026-10-08 holds 51: see [MOEVE live site model list, API of 2026-10-08 (web)](MOEVE%20live%20site%20model%20list%2C%20API%20of%202026-10-08%20%28web%29.md). The changelog's net change from 39 is 50.
- The page has no entry about energy, transparency scores or a change of the sustainability method.
