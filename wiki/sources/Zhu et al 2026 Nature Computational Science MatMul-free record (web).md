---
title: Zhu et al 2026 Nature Computational Science MatMul-free record (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, efficiency, neuromorphic, language-models, uc-santa-cruz, intel, peer-reviewed]
elements: [A]
origin: web
tier: peer-reviewed
citable: yes
url: https://www.nature.com/articles/s43588-026-01089-4
rehost: no
---

# Zhu et al 2026 Nature Computational Science MatMul-free record (web)

## Citation

Rui-Jie Zhu, Yu Zhang, Steven Abreu and others. "Scalable MatMul-free language modeling on neuromorphic hardware." Nature Computational Science, 2026. Received Aug. 19, 2025; accepted Oct. 21, 2026; published Dec. 16, 2026. DOI https://doi.org/10.1038/s43588-026-01089-4. https://www.nature.com/articles/s43588-026-01089-4. Fetched 2026-12-20. Read 2026-12-20. Cached copy: `.cache/web/2026-12-20 Zhu et al 2026 Nature Computational Science MatMul-free record.md` (original: `.cache/web/2026-12-20 Zhu et al 2026 Nature Computational Science MatMul-free record.html`).

## Bottom line

- This is the journal page of the peer-reviewed version of the MatMul-free language model paper. The page gives the abstract, the data and code statements, the funding and the reference list. The full text is behind a subscription.
- The abstract says that large language models (LLMs) can run with no matrix multiplication (MatMul) at up to 2.7B parameters.
- The abstract gives a 61% saving in training memory on graphics processing units, and gains on a multi-chip neuromorphic system.

## Background

Nature Computational Science published the article. Authors are at UC Santa Cruz, Soochow University, the University of Groningen, LuxiTech and Intel Labs. The page names the National Science Foundation (NSF) and Intel as funders. It thanks Intel for access to the neuromorphic hardware. The earlier preprint is [Zhu et al 2026 MatMul-free language modeling arXiv preprint (web)](Zhu%20et%20al%202026%20MatMul-free%20language%20modeling%20arXiv%20preprint%20%28web%29.md).

## Key claims

- "Here we show that LLMs need not rely on MatMul at all: these operations can be eliminated while maintaining strong performance at billion (B)-parameter scales." (Abstract)
- "an optimized implementation reduces memory usage by up to 61% during training through fused kernels and by 11.5 times at 14B parameters during inference with BitBLAS." (Abstract)
- "asynchronous processing achieves 5 times higher generation throughput and uses 28 times less energy than Transformer baselines on edge graphics processing units." (Abstract)
- "A preprint version of the article is available at arXiv." (Article header)
- "This work was supported in part by the US National Science Foundation under grant no. 2332166 and by Intel through an Intel Neuromorphic Research Community (INRC) grant." (Funding)
- "S.A. was an employee of Intel Corporation at the time this work was conducted, and S.B.S. is an employee of Intel Corporation." (Competing interests)

## Evidence and method

This is a journal page for a peer-reviewed article. The page lists the peer reviewers' names and a three-run measurement with 95% confidence intervals for one figure. It gives the data at https://doi.org/10.5281/zenodo.23008169 and the code on GitHub and Zenodo under the Apache License 2.0.

## Limits

- The page is a preview. It says "This is a preview of subscription content", so the library does not hold the method or the results in full text.
- Springer Nature "holds exclusive rights to this article under a publishing agreement", so the copy stays in `.cache/web/`.
- The page does not cover the cost, the access or the governance of compute.
- > ⚠️ Contradiction: the abstract gives 11.5 times at 14B parameters, 5 times and 28 times. The preprint gives "over 10×", 4 times and 10 times, and its largest model is 13B. See [Zhu et al 2026 MatMul-free language modeling arXiv preprint (web)](Zhu%20et%20al%202026%20MatMul-free%20language%20modeling%20arXiv%20preprint%20%28web%29.md). The two documents are different versions of one study.
