---
title: WMT26 general MT shared task findings, ACL Anthology 2026.wmt-main.48 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, B, benchmark, evaluation-method, machine-translation, human-evaluation, low-resource-languages, wmt, acl]
elements: [A, B]
origin: web
tier: institutional
citable: yes, attributed
url: https://aclanthology.org/2026.wmt-main.48.pdf
rehost: no
---

# WMT26 general MT shared task findings, ACL Anthology 2026.wmt-main.48 (web)

## Citation

Kocmi, Tom, and 30 co-authors. "Findings of the WMT26 General Machine Translation Shared Task: Contrastive Dynamic Human Evaluation at Scale." In *Proceedings of the Eleventh Conference on Machine Translation*, pages 873 to 923, October 28 to 29, 2026. Association for Computational Linguistics (ACL Anthology 2026.wmt-main.48). The conference was held with EMNLP 2026. https://aclanthology.org/2026.wmt-main.48.pdf. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 WMT26 general MT shared task findings, ACL Anthology 2026.wmt-main.48.pdf`, text copy `.cache/web/2026-12-24 WMT26 general MT shared task findings, ACL Anthology 2026.wmt-main.48.md`. No DOI is on the PDF.

## Bottom line

- The paper reports the 2026 General Machine Translation shared task, with 46 systems and 23 language pairs, all human evaluated. It also reports the MT test suites sub-task.
- The best system overall was Wayfinder, in the top cluster for 17 of 23 pairs. Gemini 3.1 Pro followed with 15. Human references were in the top cluster for 8 of the 12 pairs that had them.
- The run cost of translating the main test set ranged from $252 for Gemini to $4 for Tiny Aya. Low-resource languages stayed hard: most systems did not exceed 60 on them.

## Background

WMT is the yearly Conference on Machine Translation. This 21st edition had thirteen shared tasks, and the paper covers two. The organizers changed the human evaluation this year. They use a new annotation platform (Pearmut). Annotators see three translations side by side (contrastive Error Span Annotation, cESA). The organizers allocate annotation effort dynamically.

The author list includes staff of Cohere, Google, Microsoft, Meta, Tencent, Toloka AI, Alconost, Dubformer, NTT and universities. Systems from some of these companies are among those evaluated. The paper gives its data and code at github.com/wmt-conference/wmt26-general-mt.

## Key claims

- "We evaluated 46 systems in total: 30 submitted by participants and 16 consisting of translations from large language models (LLMs) and industry translation providers." (Abstract)
- "The best system overall was Wayfinder, scoring in the top cluster for 17 out of 23 language pairs." (§1)
- "Human references reached the top cluster for 8 of the 12 provided language pairs" (§1)
- "The financial cost of translation varies widely and scales closely with model performance. Expenses span from a high of $252 for Gemini, through $83 for Google Translate, down to $4 for Tiny Aya." (§1)
- "Although the top-ranked systems for some of these languages score above 80, most systems do not exceed 60." (§1). The sentence before it says "Low-resource languages remain challenging."
- "The social domain texts were most challenging to translate, while software-related texts were the easiest" (§1)
- "This setup concentrates the budget on separating the top-ranked systems, at the cost of a less reliable ranking among the remaining ones." (§5, on dynamic evaluation)
- "We no longer publish automatic evaluation scores" (§1). The paper gives the reason that it cannot prevent systems from tuning to the metrics.
- "Targeted test suites reveal that current MT systems show consistent failures on figurative language, genre shifts, and terminological nuance" (§1)

## Evidence and method

- A shared-task findings report from the organizers, with human judgments of every system. The organizers release the sources, references, translations and judgments.
- Test data come from news, social, speech, software, educational and fact-checking texts. A first stage estimates difficulty from the source alone. A new stage adds an "Artificial Crowd" that selects sources whose translations score lowest.
- Dynamic evaluation starts with a cold start of 20 documents. After that, better-ranked systems receive more annotation. Annotators pass attention checks, and about 1 percent of annotators were removed as outliers.
- Some references come from post-editing open-weight model output. The paper says it is inconclusive whether post-editing or translating from scratch is better.
- The paper lists token counts and cost for the systems that it collected through an API. For open-weight models, it ran them within 80 GB of GPU memory and turned off thinking mode for most.

## Limits

- The paper does not say that a peer-review process covered it. This page labels it `institutional`, not `peer-reviewed`.
- The cost figures cover the translation run on the main test set. They do not cover the test suites. They are not the cost of compute capacity, and the paper does not discuss public compute or California.
- The Limitations section says that the authors used six domains and two modalities, and that human annotations are noisy. It names 11 researchers who had access to all source documents before the blind set was public.
- The ranking below the top is less reliable by design. Dynamic evaluation spends effort on the top systems.
- Dynamic allocation changes how many documents each system receives, so system scores rest on different numbers of documents.
> ⚠️ Contradiction: the abstract says the pairs span "four to five domains". The introduction lists six domains, and the conclusions say "up to six domains".
> ⚠️ Contradiction with [WMT25 general MT shared task findings, ACL Anthology 2025.wmt-1.22 (web)](WMT25%20general%20MT%20shared%20task%20findings%2C%20ACL%20Anthology%202025.wmt-1.22%20%28web%29.md): the 2025 report names speech as the hardest domain and finds human references in the top cluster for 6 of 15 pairs. The 2026 report names social as the hardest, with speech second, and finds references in the top cluster for 8 of 12 pairs. The two years use different test sets, protocols and language pairs.
