---
title: Google Quota Marketplace ML chip allocation (web)
type: source
created: 2026-12-15
updated: 2026-12-15
source_count: 1
tags: [B, D, compute-allocation, pricing, market-mechanism, gpu-scheduling, google]
elements: [B, D]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2607.09802
rehost: no
---

# Google Quota Marketplace ML chip allocation (web)

## Citation

Sivan, Balasubramanian; Paes Leme, Renato; Tiuca, Mihai; and others (Google; Drexel University). "Quota Marketplace: Dynamic Pricing for Efficient Allocation of ML Training Resources." Preprint, arXiv 2607.09802, 9 Jul 2026. https://arxiv.org/pdf/2607.09802. https://arxiv.org/pdf/2607.09802. The download is not rehosted. Fetched 2026-12-15. Read 2026-12-15.

## Bottom line

- The paper describes the Quota Marketplace (QM), a market-based system that Google deployed to allocate ML training chips to teams across its business units.
- The authors say it allocates several hundreds of thousands of ML accelerators. They say its footprint is a double-digit percentage of Google's ML fleet.
- QM replaces static, quarterly chip pools with dynamic pools. It sets prices about every minute.

## Background

The authors work at Google and Drexel University. The paper describes the design, deployment and theory of QM. It proves that the mechanism has Pareto efficiency and max-min fairness. It also reports measurements from the live system and business needs that QM handles.

## Key claims

- "a big increase in company-prioritized occupancy of chips" (Section 1, Introduction)
- "ML chips is no less dynamic than their" (Section 1, Introduction)
- "inherent assumption behind the static pools’ prioritization" (Section 1, Introduction)
- "QMprovidesteamswith)againsttheseprices,QMdecides" (Section 1, Introduction (as the text copy prints it))

## Evidence and method

A preprint by the system's operators. It gives a mechanism, proofs and data from Google's own fleet. It is not peer reviewed.

## Limits

- The text copy of the PDF runs words together in two-column text. The last quote above keeps that form. Check the original PDF before you quote it.
- The data are from Google's internal fleet. They may not carry over to a shared public cluster.
- I read the abstract and the introduction. I did not read the proofs or the appendix.
