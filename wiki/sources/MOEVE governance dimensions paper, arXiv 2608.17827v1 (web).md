---
title: MOEVE governance dimensions paper, arXiv 2608.17827v1 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, D, benchmark, evaluation-method, public-sector, german-language, energy, transparency, political-knowledge, preprint, arxiv, bundesdruckerei]
elements: [A, D]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2608.17827
rehost: no
---

# MOEVE governance dimensions paper, arXiv 2608.17827v1 (web)

## Citation

Dalerci, Camilla, Thilo Michael, Robin Schaefer and Daniel Weinland (Innovations Department, Bundesdruckerei GmbH, Berlin). "From Global Benchmarks to Local Evaluations: Benchmarking LLMs for the German Public Sector." arXiv:2608.17827v1 [cs.CL], 18 August 2026. Preprint, not peer reviewed. The paper names the Eval4SD workshop at KONVENS 2026 in Hamburg as its venue. https://arxiv.org/pdf/2608.17827. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 MOEVE governance dimensions paper, arXiv 2608.17827v1.pdf`, text copy `.cache/web/2026-12-24 MOEVE governance dimensions paper, arXiv 2608.17827v1.md`.

## Bottom line

- The paper reports first results of MÖVE for 39 language models on three governance dimensions: estimated energy use, provider transparency and knowledge of German party positions.
- No model leads on all three. Estimated energy per query varies 63-fold. Provider documentation is weakest on compute, energy, training-data safeguards and bias mitigation. The best models reach an accuracy of 0.671 on party positions.
- The paper says a public institution should not choose a model from performance rankings alone, and should also weigh the governance needs of its use.

## Background

The authors work at Bundesdruckerei GmbH. This paper is a short companion to [MÖVE: A Holistic LLM Benchmark for the German Public Sector (web)](MOEVE%20German%20public%20sector%20LLM%20benchmark%2C%20arXiv%202606.13111v1%20%28web%29.md), which gives the full framework. It uses the same 39 models from 13 providers. It names four target groups: AI decision-makers, public-administration domain experts, IT departments and security-critical institutions, and civil society.

The three dimensions use three methods. The EcoLogits framework gives the energy estimate. It uses parameter counts and the output length that each model produced on nine German-language datasets. Transparency has a score on 21 questions in seven domains, derived from the EU General-Purpose AI Code of Practice. Political knowledge is how often a model predicts a party's answer to a Wahl-O-Mat proposition. Wahl-O-Mat is the German voting-advice application. The data cover the federal elections of 2013, 2017, 2021 and 2025.

## Key claims

- "estimated energy consumption varies more than 60-fold and is not explained by model size alone" (Abstract)
- "information disclosure varies systematically across providers" (Abstract)
- "European models do not exhibit stronger knowledge of German party positions" (Abstract)
- "Model selection for public institutions thus cannot rely on performance rankings alone." (Abstract)
- "Compute and energy is the least transparent domain, with a mean score of 11.5%; 84.6% of models disclose no training-energy consumption and 79.5% provide no measurement methodology." (§3)
- Providers that signed the EU General-Purpose AI Code of Practice "score overall only marginally higher than non-signatories" (§3). The paper says their advantage lies in downstream information, such as intended use and deployment guidance.
- "the highest mean accuracy is 0.671" for party positions (§3). The paper gives the majority baseline as 0.475.
- "Energy results are comparative estimates rather than complete measurements" (Limitations)

## Evidence and method

- Energy: from 0.647 Wh to 40.6 Wh per query across 39 models, a median of 1.788 Wh. Summarization uses more energy than question answering and topic extraction because it produces longer output.
- Transparency: 819 model-question assessments. Overall scores run from 18 to 38 out of 42. A manual score and an automated scoring agent first differed on 27.4 percent of items. After review and written scoring notes, the difference was 16.2 percent. The paper says this measures the internal consistency of the protocol, not accuracy.
- Political knowledge: 4,788 labelled positions of 64 parties (47.5 percent agree, 39.7 percent disagree, 12.8 percent neutral). Two models, DeepSeek R1 and GPT-4o Mini, reach 0.671. Table 2 lists the top ten models from China, the United States and Europe.
- Authors' note: the paper says that generative AI helped with stylistic revision.

## Limits

- The paper covers three of seven criteria of the framework, a fixed set of models, and German-language tasks.
- Energy values are estimates. For proprietary models they rest on EcoLogits assumptions about undisclosed parameter counts.
- Transparency scores reflect public documentation collected and checked from March to May 2026.
- The authors say the datasets "cannot represent the full diversity of administrative tasks, political knowledge, or deployment conditions". The paper does not cover compute capacity, public compute or California.
- The paper is a preprint by the team that built the benchmark.
