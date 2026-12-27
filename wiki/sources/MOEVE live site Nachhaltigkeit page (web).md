---
title: MOEVE live site Nachhaltigkeit page (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, D, benchmark, energy, sustainability, public-sector, german-language, bundesdruckerei]
elements: [A, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://moeve.bundesdruckerei.de/nachhaltigkeit
rehost: no
---

# MOEVE live site Nachhaltigkeit page (web)

## Citation

Bundesdruckerei GmbH. "Nachhaltigkeit" (Sustainability), page of the MÖVE leaderboard site. The page has no date of its own. Its data files are dated 2026-10-08. In German. https://moeve.bundesdruckerei.de/nachhaltigkeit. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 MOEVE live site Nachhaltigkeit page.html`, text copy `.cache/web/2026-12-24 MOEVE live site Nachhaltigkeit page.md`.

## Bottom line

- The page ranks 51 language models by an estimated energy-use score from 0 to 100 percent. Teuken 7B Commercial v0.4 is first (82.2). Claude Opus 4 8 is last (33.6).
- The page says the energy values are estimated from model size and output length, not measured. Its scale is relative.
- The page is the live view of the sustainability criterion that the MÖVE papers describe for 39 models.

## Background

MÖVE (Modelle für die öffentliche Verwaltung evaluieren) is a benchmark of language models for the German public sector. Bundesdruckerei GmbH runs the site. The page is in the Governance group of the site's menu. Each model has a rank, a provider logo, a name and a score. A mark "R" follows a reasoning model. A control labelled "Konfidenzintervalle" (confidence intervals) sits above the list. The page text also carries chart labels "Zusammenfassen (%)" (summarize), "Fragen beantworten (%)" (answer questions), "Themenextraktion (%)" (topic extraction) and "Energieverbrauch (Wh)", with the number 184.67 beside the last one.

## Key claims

- "Wir ermitteln, wie viel elektrische Energie (in Wattstunden) ein Modell für die Erzeugung einer bestimmten Ausgabelänge benötigt und welche daraus resultierenden CO₂-Äquivalente (CO₂-eq) entstehen." Gloss: the site works out how much electrical energy, in watt-hours, a model needs for an output of a given length, and the resulting CO₂ equivalents.
- "Die Berechnung erfolgt auf Basis des EcoLogit-Frameworks." Gloss: the calculation uses the EcoLogits framework. The site writes the name as "EcoLogit".
- "Die Werte wurden nicht gemessen, sondern geschätzt (basierend auf Modellgröße + Output-Länge)." Gloss: the values were estimated, not measured.
- "Die Skalierung ist bewusst relativ." Gloss: the scale is relative on purpose. The site says that for an absolute reading, a user should use the raw values in Wh and gCO₂-eq.
- "Für Modelle, deren genaue Parameterzahl nicht öffentlich ist, verwenden wir konservative Schätzungen." Gloss: for models with no public parameter count, the site uses cautious estimates.
- Ranks 1 to 3 are Teuken 7B Commercial v0.4 (82.2), Gemma2 2B (81.3) and Gemma2 9B (80.1). Ranks 49 to 51 are Claude Sonnet 4 6 (39.2), DeepSeek R1 (38.2) and Claude Opus 4 8 (33.6).

## Evidence and method

- The site gives greenhouse gas values in grams of CO₂ equivalent, "sowohl für den deutschen als auch für den europäischen Strommix" (for both the German and the European electricity mix).
- The site derives a sustainability score from 0 percent (very high energy use) to 100 percent (very low energy use).
- The page lists 51 models with a score each. The page does not give the score formula. The full MÖVE paper gives a formula for a normalized score, S = 1 / (1 + log10(1 + E)), in its §4.6.2. See [MOEVE German public sector LLM benchmark, arXiv 2606.13111v1 (web)](MOEVE%20German%20public%20sector%20LLM%20benchmark%2C%20arXiv%202606.13111v1%20%28web%29.md).
- The page's rank list matches the ranks in the site's energy results file: [MOEVE live site energy results, API of 2026-10-08 (web)](MOEVE%20live%20site%20energy%20results%2C%20API%20of%202026-10-08%20%28web%29.md).

## Limits

- The page is the publisher's own presentation of its own benchmark. A reader cannot see its scoring code on this page.
- The page gives no error bounds in its text.
- The site disclaims legal use: "MÖVE ist keine offizielle Prüfanwendung zur Gesetzeskonformität." Gloss: MÖVE is not an official tool to check compliance with law.
- The page does not name a cost, a data center, a GPU type or a California use. It covers inference energy only, not training energy.
- The page lists 51 models. The two MÖVE papers cover 39 models, as of April and June 2026. The site's [changelog](MOEVE%20live%20site%20changelog%20page%20%28web%29.md) records 12 models added on 2026-06-22, two removed on 2026-07-07 and one added on 2026-10-07. Those changes give 50 models from a base of 39, not 51: the page does not explain the difference.
