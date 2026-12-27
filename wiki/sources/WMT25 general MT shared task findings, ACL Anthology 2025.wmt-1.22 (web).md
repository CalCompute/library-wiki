---
title: WMT25 general MT shared task findings, ACL Anthology 2025.wmt-1.22 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, benchmark, evaluation-method, machine-translation, human-evaluation, low-resource-languages, wmt, acl]
elements: [A]
origin: web
tier: institutional
citable: yes, attributed
url: https://aclanthology.org/2025.wmt-1.22.pdf
rehost: no
---

# WMT25 general MT shared task findings, ACL Anthology 2025.wmt-1.22 (web)

## Citation

Kocmi, Tom, and 28 co-authors. "Findings of the WMT25 General Machine Translation Shared Task: Time to Stop Evaluating on Easy Test Sets." In *Proceedings of the Tenth Conference on Machine Translation (WMT), Volume 2: Shared Task Papers*, pages 355 to 413, November 8 to 9, 2025. Association for Computational Linguistics (ACL Anthology 2025.wmt-1.22). The conference was held with EMNLP 2025. https://aclanthology.org/2025.wmt-1.22.pdf. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 WMT25 general MT shared task findings, ACL Anthology 2025.wmt-1.22.pdf`, text copy `.cache/web/2026-12-24 WMT25 general MT shared task findings, ACL Anthology 2025.wmt-1.22.md`. No DOI is on the PDF.

## Bottom line

- The paper reports the 2025 General Machine Translation shared task. The organizers evaluated 60 systems with professional human annotators on hard, document-level test sets.
- The best system overall was Gemini 2.5 Pro. It was in the top cluster for 14 of the 16 language pairs that had human evaluation. Human reference translations were in the top cluster for only 6 of 15 pairs.
- Automatic metric rankings did not match human rankings. The paper says human evaluation stays the final judge. Speech was the hardest domain, and the lowest-resource languages scored worst.

## Background

WMT is the yearly Conference on Machine Translation. This is its 20th edition. It describes one of ten shared tasks held in 2025. Participants built systems for the language pairs. The organizers also collected outputs from named large language models (LLMs) and three online translation services.

The author list includes staff of Cohere, Google, Microsoft, Toloka AI, Dubformer, the Gates Foundation and universities. Systems from some of these companies are among those the paper evaluates. The paper gives its data and code at github.com/wmt-conference/wmt25-general-mt.

## Key claims

- "We evaluated 60 systems in total: 36 submitted by participants and 24 consisting of translations we collected from large language models (LLMs) and popular online translation providers." (Abstract)
- "This year, we focused on creating challenging test sets by developing a difficulty sampling technique and using more complex source data." (Abstract)
- "The best system overall, was Gemini 2.5 Pro, which was in top cluster in 14 language pairs" (§1)
- "Human references are in the winning cluster for only six out of 15 language pairs" (§1). The paper adds that this "could also reflect the stylistic or lexical preferences of the annotators." (§7.2)
- "The speech domain texts were most challenging to translate (likely due to ASR errors) while literary texts were the easiest" (§1)
- "Even the top-performing system often fails to achieve a score above 90" (§6.1)
- "Analysis from six specialized test suites reveals that state-of-the-art (SOTA) systems still struggle with robustness to non-standard input, linguistic complexity, domain-specific terminology and gender choice/agreement in particular language pairs." (§1)
- "This significantly affected the automatic evaluation of such models giving them artificially higher scores." (§10). The sentence before it says some models used pretrained quality metrics in training.

## Evidence and method

- A shared-task findings report from the organizers. The data are the systems' translations and the human judgments of them. All are released.
- Source texts are documents from news, literary, speech, social, educational and dialogue domains in Czech, English and Japanese. The organizers used a difficulty estimator to keep the hardest documents.
- Professional translators and linguists scored outputs with Error Span Annotation (ESA). Two pairs, English to Korean and Japanese to Chinese, used Multidimensional Quality Metrics (MQM). Systems are ranked in statistical clusters.
- The LLMs ran with a zero-shot prompt, temperature zero and whole-document input. The paper lists token counts and cost. Gemini 2.5 Pro cost $250.8 for the run, and Qwen2.5-7B cost $2.0. Open-weight prices are estimates from together.ai.
- The paper states that Shy-hunyuan-MT placed first for all but one language pair in the automatic ranking, and ranked lower in the human evaluation. It is the best constrained system, in the winning cluster for 11 pairs.

## Limits

- The paper does not say that a peer-review process covered it. This page labels it `institutional`, not `peer-reviewed`.
- It tests translation. It does not discuss compute capacity, public compute, cost to a public body, or California.
- It uses three to five domains. Its own Limitations section says that it "simplified this approach". It says that human annotations are noisy and that annotators use different ranking strategies.
- The authors run the task and also work at companies whose systems it ranks.
> ⚠️ Contradiction: the abstract says "30 language pairs" and human evaluation for "half of these pairs". The introduction lists 16 pairs with human evaluation and 15 more in an automatic-only subtrack, which makes 31. The paper does not reconcile the counts.
> ⚠️ Contradiction: the abstract says "four to five different domains". Section 2 says "We collected data from six domains". The paper says that not every pair covers every domain.
- Human references were available for 15 of the 16 human-evaluated pairs, so the "6 of 15" figure leaves one pair out.
