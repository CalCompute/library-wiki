---
title: Sheng et al 2019 EMNLP Woman Worked as a Babysitter (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, bias, fairness, language-models, usc, ucla, peer-reviewed, emnlp]
elements: [A]
origin: web
tier: peer-reviewed
citable: yes
url: https://aclanthology.org/D19-1339.pdf
rehost: no
---

# Sheng et al 2019 EMNLP Woman Worked as a Babysitter (web)

## Citation

Emily Sheng, Kai-Wei Chang, Premkumar Natarajan and Nanyun Peng (Information Sciences Institute, University of Southern California; Computer Science Department, University of California, Los Angeles). "The Woman Worked as a Babysitter: On Biases in Language Generation." Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing, pages 3407-3412, Hong Kong, China, Nov. 3-7, 2019. Association for Computational Linguistics. https://aclanthology.org/D19-1339.pdf. The file gives no DOI.

The download is not rehosted. Cached copy: `.cache/web/2026-12-19 Sheng et al 2019 EMNLP Woman Worked as a Babysitter.pdf` (Markdown copy beside it). Fetched 2026-12-19. Read 2026-12-19.

## Bottom line

- The paper measures bias in text that language models generate from prompts that name demographic groups.
- It defines "regard" towards a demographic as the measure, because sentiment scores miss some bias.
- It reports that text from state-of-the-art language models contains biases towards different demographics.

## Background

The authors are at USC and UCLA. They study GPT-2, OpenAI's publicly available language model of 2019. They build a manually annotated data set and an automatic regard classifier.

## Key claims

- "We present a systematic study of biases in natural language generation (NLG) by analyzing text generated from prompts that contain mentions of different demographic groups." (Abstract)
- "Together, these methods reveal the extent of the biased nature of language model generations." (Abstract)
- "In this work, we show that samples generated from state-of-the-art language models contain biases towards different demographics, which is problematic for downstream applications that use these language models." (Discussion and future work)
- "Through annotations and classification experiments, we show that regard can be reliably annotated and feasibly used to build an automatic classifier." (Discussion and future work)

## Evidence and method

- A peer-reviewed conference paper (EMNLP-IJCNLP 2019) with annotated generated text and classifier experiments.
- The authors chose the prompt keywords by hand.

## Limits

- It tests 2019 models, not current ones.
- It reports no use of public compute and no California policy.
- The authors say that more automatic methods could extend their keyword method.
