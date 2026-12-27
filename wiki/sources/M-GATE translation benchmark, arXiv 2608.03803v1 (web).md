---
title: M-GATE translation benchmark, arXiv 2608.03803v1 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, benchmark, evaluation-method, multilingual, translation, grammar, low-resource-languages, preprint, arxiv, rws]
elements: [A]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2608.03803
rehost: no
---

# M-GATE translation benchmark, arXiv 2608.03803v1 (web)

## Citation

Burkert, Tomáš, Angelika Peljak-Łapińska and David Zelený (RWS TrainAI). "M-GATE: Multilingual Grammar, Accuracy in Translation, and Efficiency Benchmark for Large Language Models." arXiv:2608.03803v1 [cs.CL], dated 2026-08-04 on its first page. Preprint, not peer reviewed. https://arxiv.org/pdf/2608.03803. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 M-GATE translation benchmark, arXiv 2608.03803v1 (web).pdf`, text copy `.cache/web/2026-12-24 M-GATE translation benchmark, arXiv 2608.03803v1 (web).md`.

## Bottom line

- M-GATE tests 53 AI models in 82 configurations on 30 languages, with two tasks: grammatical error detection and round-trip translation. A third measure, tokenizer efficiency, is supplementary.
- The paper finds that fluency and proficiency come apart. Models translate competently, yet the best reaches a Matthews correlation coefficient (MCC) of only 0.36 on adversarial grammar items, and most sit near chance.
- Translation quality tracks a language's share of pretraining data (r = 0.86) and the gap to low-resource languages is narrowing across model releases.

## Background

The authors work at RWS, in its TrainAI team. The paper says professional linguists from the RWS language community wrote and cross-checked the grammar items and scored the human-validation sample. The 30 languages are in three tiers of ten, from high-resource (English, Spanish, Chinese) to low-resource (Dzongkha, Fijian, Kinyarwanda). The authors included a language only if it has a settled written standard with a prescriptive authority.

The grammar task uses about 100 "stumper" sentences per language. Three linguists for each language wrote them to trick AI models, and two other linguists reviewed each one. An item qualified only if it tricked at least two of five panel models. The translation task uses the same 100 English sentences for 29 target languages. A model translates a sentence into the target language, and then back into English in a separate request. A panel of three small models from three providers scores the English round trip from 1 to 5. Test items are private. The paper releases only illustrative examples, and a public leaderboard is at m-gate.ai.

## Key claims

- "Fluency is the ability to generate text that looks right." (§1.1)
- "On grammar, no model approaches reliable detection: the best reaches an MCC of only 0.36 (Gemini 3.1 Pro), and most models sit near chance (§5.4.5)." (§5.1)
- "The median model is statistically indistinguishable from chance (MCC −0.02)." (§5.4.5)
- "Models systematically under-flag" (§5.4.5). The paper adds that models "flag an error only 45% of the time" on a balanced set.
- "we find a strong correlation between the log of the Common Crawl share and the average normalized translation score across the 29 target languages (Pearson r = 0.86, 95% CI [0.73, 0.94]" (§5.4.1)
- "low-resource averages rise from 0.33 to 0.51" (§5.4.4). The paper says this reading compares newer models with older ones, not change inside one system.
- "For translation, score rises clearly with cost: the rank correlation between a configuration’s normalized translation score and the total cost of its run is 0.71" (§5.4.3). For grammar the paper gives a Spearman correlation of 0.44.
- "Our results suggest that current models should not yet be trusted as autonomous grammatical reviewers where linguistic correctness is critical, even for languages where their generative fluency is high." (§6.1)

## Evidence and method

The paper is a benchmark paper with its own data and results. It evaluates 53 models in 82 configurations. Its headline numbers are these:

- Translation: normalized scores on the hard subset run from 0.40 (Nemotron 3 Super) to 0.82 (GPT-5.5 with high reasoning). Scores are about 0.85 for high-resource European languages and below 0.35 for the lowest-resource languages.
- Grammar: mean MCC runs from 0.36 (Gemini 3.1 Pro) to −0.34 (Qwen 3-235B). On linguist-written items that were not adversarially selected, the same models reach an MCC of 0.68 to 0.94.
- Cost: the price of a full grammar run spans about 0.02 to 240 US dollars across configurations.
- Judge validation: on 300 round trips, the mean of the three LLM judges correlates with the mean of three professional annotators at r = 0.78. Agreement among the judges (Krippendorff's alpha 0.82) is higher than among the annotators (0.69). The judges score 0.21 points lower than the annotators on average.
- Self-preference: a judge scores output from its own maker about 0.025 points higher on the 1 to 5 scale. The paper reports that this is small against the spread between models.

## Limits

- Test items are private, so a reader cannot rerun them. The paper says items are sent to model providers and that exposure can build up over time.
- Grammar scores are relative. The authors selected the items against models, so the scores "should not be read as an estimate of how well a model handles ordinary text". Items differ by language, so grammar scores cannot be compared across languages.
- The selection of items against a five-model panel lowers the scores of those models and their families. The paper measures this effect. On items that never used a given panel family, the panel families gain against the field: Meta +0.11 MCC, DeepSeek +0.07, xAI +0.07.
- Round-trip translation does not separate a failure on the way out from a failure on the way back. The benchmark covers English to a target language and back, not translation between two non-English languages.
- Human validation covers twelve of the 29 target languages. The annotators score only the English round trip.
- Two AI models drafted the translation source sentences, and experts reviewed them.
- The language set favours languages with a settled, institutionally supported written standard, and leaves out languages with contested standards.
- Results are a snapshot of models released up to the paper's date. Few models in the set were released before 2025.
- The paper's figure 6 inset counts 21 of 53 models above chance. The text says 29 of 53 are at or below chance. The paper explains that the two counts use different measures and need not sum to 53.
- The paper is a preprint by the team that built the benchmark. It does not discuss compute capacity, public compute, public-sector use or California.
