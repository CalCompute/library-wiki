---
title: CitizenQuery benchmark, arXiv 2602.04064 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, benchmark, evaluation-method, public-sector, government-information, factuality, abstention, preprint, arxiv, uk]
elements: [A]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2602.04064
rehost: no
---

# CitizenQuery benchmark, arXiv 2602.04064 (web)

## Citation

Majithia, Neil, Rajat Shinde, Zo Chapman, Prajun Trital, Jordan Decker, Manil Maskey, Elena Simperl and Sir Nigel Shadbolt. "The CitizenQuery Benchmark: A Novel Dataset and Evaluation Pipeline for Measuring LLM Performance in Citizen Query Tasks." arXiv:2602.04064v1 [cs.CY], 2026-02-05. Preprint, not peer reviewed. https://arxiv.org/pdf/2602.04064. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 CitizenQuery benchmark, arXiv 2602.04064.pdf`, text copy `.cache/web/2026-12-24 CitizenQuery benchmark, arXiv 2602.04064.md`.

## Bottom line

- CitizenQuery-UK is a dataset of 22,066 pairs of a question and an answer, made from public information on gov.uk. It tests whether a language model answers questions about UK government services correctly.
- The authors test 11 models on the first public split of 7,355 rows. Mean factuality scores (F1@K) run from 0.7450 to 0.8725 in the zero-shot setting.
- The models almost never decline to answer (0.00% to 1.37% of responses) and they write far more facts than gov.uk does. The paper says that the spread of scores is wide enough to undermine trust.

## Background

The authors come from the Open Data Institute (London), the University of Alabama in Huntsville, Georgia Tech, King's College London and Oxford. Two of them are also affiliated with the Office of Data Science and Informatics at NASA's Marshall Space Flight Center. A first version, "OpenGovCorpus," went to a NeurIPS 2025 workshop. The acknowledgments say the work happened during a fellowship at the Open Data Institute and used NASA office resources and compute. They thank staff of the UK Department for Science, Innovation and Technology and of the Government Digital Service.

The data set has three public splits and one private hold-out split. It covers the 16 domains of the gov.uk home page and 139 subdomains. An AI model (Qwen 2.5 72B-Instruct) wrote the pairs from gov.uk pages, three times for each page, for a set of personas. The paper bases the questions on the style of public forum posts, mainly from Reddit. Each pair has a persona with an age group, education level, digital literacy, profession, income level and UK region.

## Key claims

- "there are no benchmark datasets or suites that can be used to evaluate LLM" performance in the context of citizen queries (§1).
- "We select this approach rather than SAFE because of the nature of the domain of public services: there is only one source of authoritative truth that can answer a citizen query (text on a government website, in this case gov.uk)" (§5.1)
- "In zero-shot experiments, we observe extremely low abstention rates" (§6)
- Section 7 has the heading "AI likes to talk: abstention is low, verbosity is high." (§7)
- "open-weight models display impressive utility; both the Llama and Qwen series perform competitively against closed-source models" (§7)
- On choosing one model: "where only one AI model is selected for use and contracted or licenced for a long period of time, could be extremely detrimental if other models and families continue to improve" (§7).
- "this variance represents a significant barrier to reliability and, therefore, trust." (§7)
- "We note that this quality assurance is a snapshot in time; as UK government policies and services change, information in the current version of the dataset will become outdated and insufficient for model evaluation." (§4.1)

## Evidence and method

The paper gives a new dataset, a method and results.

- Method: the authors adapt FActScore. A classifier detects abstention. Llama 3.1 8B Instruct splits each answer into single facts and checks each fact against the expected answer. The paper scores factuality as F1@K and verbosity as the difference in the count of facts (ΔK) from the expected answer. All runs use temperature 0.0.
- Zero-shot result (Table 3): Claude 4.5 Haiku has the highest mean F1@K (0.8725) and the highest ΔK (+16.63). Kimi K2 Instruct has the lowest mean (0.7450) and the highest abstention (1.37%). Gemini 3 Flash has the lowest ΔK (+5.40). Standard deviations run from 0.1827 to 0.3329.
- Few-shot result (Table 4): with three example pairs in the prompt, mean F1@K falls for 6 of the 11 models and rises for 5. The paper says the results "indicate unexpected behaviour".
- Human check: three annotators reviewed a sample of 100 pairs twice. The abstention detector marked a valid answer as an abstention in about 0.67% of cases.
- Models: Claude 4.5 Haiku, Gemini 3 Flash, GPT-OSS-20B, Kimi K2 Instruct, two Llama models, Qwen3 32B and four ChatGPT models (4o, 4.1, 5.2 and o3). The ChatGPT models ran on a sample of 500 rows.

## Limits

- The expected answers are AI-written text from gov.uk pages. The paper asserts that each one is a perfect semantic copy of its page. It does not report a human-checked error rate for them beyond the sample of 100 pairs.
- A Llama 3.1 8B model is also the judge, so its own score "may therefore reflect self-preference bias". The paper cites literature that disputes the size of this effect.
- Gov.uk changes, and the expected answers do not. The paper plans periodic updates.
- The data covers English-language UK government content only. It says nothing about California or any other U.S. government, and it does not discuss compute capacity.
- The paper has no cost or runtime figures for the models.

> ⚠️ Contradiction: In §7 the paper says that "Qwen3-32B achieving the highest median score in few-shot settings". Table 4 of the same paper gives Qwen3 32B a median of 0.9412, below ChatGPT 5.2 (0.9630) and ChatGPT o3 (0.9600).

> ⚠️ Contradiction: In §7 the paper says that ChatGPT 5.2 "both says more in few-shot scenarios and gets less correct than in zero-shot ones". Tables 3 and 4 give ChatGPT 5.2 a lower ΔK in the few-shot setting (+12.48 against +14.17) and a higher mean F1@K (0.8203 against 0.8104). The ChatGPT o3 rows fit the sentence: ΔK +15.11 against +14.01, mean 0.7796 against 0.8099.

> ⚠️ Contradiction: In §6 the paper says that in the few-shot setting "average F1@K scores are lower than in zero-shot context". Tables 3 and 4 give a higher mean F1@K in the few-shot setting for 5 of 11 models: Kimi K2 Instruct, Qwen3 32B, ChatGPT 4o, 4.1 and 5.2.
