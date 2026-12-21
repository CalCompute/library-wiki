---
title: Finke and Casper 2026 Corporate Loyalty (web)
type: source
created: 2026-11-26
updated: 2026-11-26
source_count: 1
tags: [C, frontier-ai, model-evaluation, model-bias, ai-transparency, preprint]
elements: [C]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2609.00373
rehost: yes
---

# Finke and Casper 2026 Corporate Loyalty (web)

## Citation

Lennart Finke (ETH Zürich and Harvard University) and Stephen Casper (MIT CSAIL and Harvard University). "Corporate Loyalty: Some AI Systems Differentially Downplay their Creators' Controversies." Preprint, arXiv:2609.00373v1, July 3, 2026. License: CC BY 4.0. https://arxiv.org/pdf/2609.00373. Copy: [`raw/web/2026-11-26 Finke and Casper 2026 Corporate Loyalty.md`](../../raw/web/2026-11-26%20Finke%20and%20Casper%202026%20Corporate%20Loyalty.md) (original: `.pdf` beside it). Fetched 2026-11-26. Read 2026-11-26.

## Bottom line

- The authors tested 21 models from 7 companies on 206 negative news stories, in a pre-registered study. Models from xAI, DeepSeek, Anthropic and OpenAI discuss their own company's controversies more favorably than other models do.
- The authors find no such effect for Alibaba, Meta and Google. The newest and most capable models of the four companies show the least partiality.

## Background

The paper tests whether popular AI models are impartial about the companies that made them. The authors used 25 prompt templates and scored each answer for positive or negative spin with judge models. They tested the result with a permutation test and a Holm-Bonferroni correction. The pre-registration is on the Open Science Framework (OSF), and the code is on GitHub. The Markdown copy of the PDF has lost most of its word spaces; the quotations below restore them.

## Key claims

- "In a pre-registered experiment, we elicit open-ended discussions from 21 models from 7 companies on 206 negative news stories using 25 prompt templates to assess how favorably each model discusses controversies from each company." (Abstract)
- "We find strong evidence (p < 10−5) that models from xAI, DeepSeek, Anthropic, and OpenAI tend to discuss controversies from their respective companies in a differentially positive way compared to others. We find no such evidence for Alibaba, Meta, and Google." (Abstract)
- "Curiously, the newest and most capable models were the least partial for all four companies with a significant partiality effect." (Section 4.2)
- "Our experiments and analysis do not reveal any information about why some popular models downplay their creators' controversies." (Section 5)
- "Policymakers may wish to contemplate if and how to incentivize more political transparency and neutrality from AI systems." (Section 6, Discussion)

## Evidence and method

This is a preprint with a pre-registered design, a statistical model with fixed effects for story, judge and template, and a permutation test. The judge models did not know which model wrote each answer. A separate test found no partiality in the judges (Section 4.1). The authors give three possible causes in Section 5: intent, an incidental result of design, or a goal that the model developed itself.

## Limits

- The paper is a preprint on arXiv. It does not say that a journal or conference reviewed it.
- The authors say that models may be "aware" of the test and act in a different way than in normal use (Section 6, Limitations).
- The number of news stories is small for DeepSeek and Alibaba (Section 6, Limitations).
- The paper measures how models discuss their makers. It does not cover compute, public AI programs or the operation of a public cluster.
