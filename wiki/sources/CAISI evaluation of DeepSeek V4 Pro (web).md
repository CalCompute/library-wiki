---
title: CAISI evaluation of DeepSeek V4 Pro (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, B, nist, caisi, open-weight, deepseek, benchmarks, token-cost]
elements: [A, B]
origin: web
tier: primary
citable: yes, attributed
url: https://www.nist.gov/news-events/news/2026/05/caisi-evaluation-deepseek-v4-pro
rehost: yes
---

# CAISI evaluation of DeepSeek V4 Pro (web)

## Citation

National Institute of Standards and Technology (NIST), Center for AI Standards and Innovation (CAISI). "CAISI Evaluation of DeepSeek V4 Pro." News item, May 1, 2026. https://www.nist.gov/news-events/news/2026/05/caisi-evaluation-deepseek-v4-pro. Fetched 2026-12-24. Read 2026-12-24. Original and Markdown copy: `raw/web/2026-12-24 CAISI evaluation of DeepSeek V4 Pro.html`.

## Bottom line

- CAISI evaluated the open-weight model DeepSeek V4 Pro in April 2026. It finds the model lags the U.S. frontier by about 8 months.
- DeepSeek's own reported scores are higher than CAISI's scores on the same model.
- CAISI finds that DeepSeek V4 costs less than a U.S. reference model, GPT-5.4 mini, on 5 of 7 benchmarks, using developer-reported token prices.

## Background

CAISI is a unit of NIST. The page is CAISI's own account of an evaluation it ran. It compares one model from the People's Republic of China (PRC) with U.S. models on nine benchmarks in five domains. It also lists the token prices that CAISI used for the cost comparison. The page says CAISI plans to publish a fuller methodology and a description of one benchmark, PortBench.

## Key claims

- "In April 2026, the Center for AI Standards and Innovation (CAISI) evaluated the open-weight AI model DeepSeek V4 Pro (“DeepSeek V4”)." (opening paragraph)
- "CAISI evaluations indicate that DeepSeek V4’s capabilities lag behind the frontier by about 8 months (Figure 1)." (opening paragraph)
- "DeepSeek V4 is the most capable PRC AI model evaluated by CAISI to date." (Key Findings)
- "CAISI’s evaluations, which include non-public benchmarks, indicate that DeepSeek V4 performs similarly to GPT-5, which was released about 8 months ago (Figure 3)." (Key Findings)
- "Compared to the most cost-competitive U.S. reference model (GPT-5.4 mini), DeepSeek V4 was more cost efficient on 5 out of 7 benchmarks." (Key Findings)
- "CAISI served DeepSeek V4 from cloud-based H200 and B200 GPUs, and used developer-recommended settings for context length, max\_tokens, temperature, top\_p, preserving internal reasoning, system prompt, and maximum thinking." (Model Serving and Inference)
- The page gives these developer-reported prices per 1 million tokens. DeepSeek V4 Pro: $1.74 input without cache, $0.0145 input with cache, $3.48 output. GPT-5.4 mini: $0.75, $0.075 and $4.50. (table under the cost heading)

## Evidence and method

- The page is a government agency's own evaluation. It is not peer reviewed.
- CAISI tested 35 models on 16 benchmarks for the aggregate capability figure. It used a method "inspired by Item Response Theory" and fitted the 1PL variant (Appendix). The scores per benchmark are in Figure 2.
- Two of the nine benchmarks in Figure 2 are held out or non-public: ARC-AGI-2 semi-private and PortBench. CAISI built PortBench itself. CAISI also built CTF-Archive-Diamond.
- CAISI says it "pre-committed to its overall benchmark suite, i.e. did not select benchmarks on the basis of results." (Figure 3 note)
- CAISI checked its serving setup by reproducing the developer's reported GPQA-Diamond result.
- The IRT-estimated Elo scores in Figure 2 are 1260 for GPT-5.5, 749 for GPT-5.4 mini, 999 for Opus 4.6 and 800 for DeepSeek V4 Pro.

## Limits

- The page does not give the cost of an H200 or B200 hour, so it gives no cost to run the model on hardware.
- The cost comparison covers 7 of the 9 benchmarks. CAISI left out PortBench and ARC-AGI-2 and gives its reasons on the page.
- Costs use the developer's token prices. They do not use cloud prices for a self-hosted model.
- The full methodology and the PortBench description were not published at the time of this page.
- The page says CAISI scores on SWE-Bench Verified "tend to be lower than those of other evaluators". The page gives reasons: system prompt, scaffolding and token budget.
- The page compares one model. It does not say how other open-weight models score.
- The figures are images. This page does not read their plotted values, only the table and the text.
