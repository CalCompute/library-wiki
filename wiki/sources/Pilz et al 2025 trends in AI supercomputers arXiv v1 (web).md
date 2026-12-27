---
title: Pilz et al 2025 trends in AI supercomputers arXiv v1 (web)
type: source
created: 2026-12-21
updated: 2026-12-21
source_count: 1
tags: [A, B, ai-supercomputers, gpu-clusters, epoch-ai, private-sector-share, power, hardware-cost, preprint]
elements: [A, B]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/html/2504.16026v1
rehost: no
---

# Pilz et al 2025 trends in AI supercomputers arXiv v1 (web)

## Citation

Pilz, Konstantin F., James Sanders, Robi Rahman and Lennart Heim. "Trends in AI Supercomputers." arXiv:2504.16026v1 [cs.CY], 22 April 2025. Preprint, not peer reviewed. Version 1. License on the page: CC BY 4.0. Authors' affiliations: Georgetown University, Epoch AI and the Centre for the Governance of AI.

https://arxiv.org/html/2504.16026v1. The consortium's wiki fetched it 2026-12-21. Read 2026-12-21. The copy names no journal or venue.

Not rehosted. The file stays in the local cache: `.cache/web/2026-12-21 Pilz et al 2025 trends in AI supercomputers arXiv v1.html` (Markdown copy beside it). Read the original at the address above.

## Bottom line

- The paper builds a dataset of about 500 AI supercomputers from 2019 to 2025. The performance of the leading systems doubled every nine months. Power needs and hardware cost each doubled every year.
- Companies' share of total AI supercomputer performance rose from 40% in 2019 to 80% in 2025. The public sector's share fell below 20%.
- The United States hosts about 75% of the performance in the dataset and China about 15%. The authors estimate that the dataset covers 10-20% of all AI supercomputers.

## Background

The authors define an AI supercomputer as a system that can support training of large-scale AI models and sits on one contiguous campus. The system must also reach at least 1% of the performance of the leading system when it first became operational. The dataset is kept by Epoch AI. This library holds its page, [Epoch AI GPU clusters (web)](Epoch%20AI%20GPU%20clusters%20%28web%29.md). It also holds a data insight that reuses the sector figures, [Epoch AI supercomputer performance share by sector (web)](Epoch%20AI%20supercomputer%20performance%20share%20by%20sector%20%28web%29.md).

## Key claims

- "The computational performance of leading AI supercomputers has doubled every 9 months, driven by deploying more and better AI chips" (Executive Summary)
- "industry’s share of total AI compute surged from 40% in 2019 to 80% in 2025, as the public sector’s share fell below 20%" (Executive Summary)
- "The largest known public AI supercomputer, Lawrence Livermore’s El Capitan, now only achieves 22% of the computational performance of the largest known industry AI supercomputer, xAI’s Colossus." (3.1.3)
- "the most expensive government projects, Frontier and El Capitan, cost only $600M each." (4.4)
- "The ownership of systems does not inherently determine compute access because researchers can rent AI supercomputers through cloud companies" (4.4)
- "renting large quantities of AI chips—beyond a few thousand—for even short durations can still be prohibitively expensive for academic researchers" (4.4)
- "We only capture between 10 and 20% of all AI supercomputers that fall within our definition." (3.4)
- "We also likely cover government AI supercomputers much better than industry systems, since governments tend to be much more transparent about their projects." (3.4)

## Evidence and method

- Data collection used the Google Search API, existing compilations of supercomputers and manual searches. The paper names company announcements, Top500 entries and Epoch AI's notable AI models dataset as the main sources (Data collection).
- The dataset has 501 systems for 2019 to 2025 and 225 earlier systems.
- The authors sort each owner into one of three groups.
  - Private: a company.
  - Public: a government entity or a university.
  - Public/private: owners from both sectors, or a private project with more than 25% of its funding from a government.
- The paper gives growth rates with confidence intervals. Leading industry systems grew 2.7 times a year and leading public systems 1.9 times.
- It extends the trends to 2030: 2 million chips, a $200 billion hardware cost and 9 GW of power.
- Appendix C compares the dataset with chip production and company reports to estimate coverage.

## Limits

- Coverage is 10-20% of all such systems. The paper says a single added system "can significantly change the overall distribution".
- Coverage differs by sector and company: about 43% for Meta, 10% for AWS and 0% for Apple. The authors also cover Chinese systems poorly.
- The paper says that system location does not set who uses the compute, because many systems are open through cloud services.
- Owner-reported power covers 15% of the systems. The authors estimate the other 85% from chip type and count, and their method gives theoretical peak power, not use. Reported cost figures cover a limited subset of systems, mostly public sector ones (Appendix B.4.1 and B.5.1).
- The 2030 figures extend past trends. The paper states them as what follows "If the observed trends continue".
- The paper has no California breakdown. It does not count compute at universities or state programs below the leading-system threshold.
- Version 1 only. A later version or a journal record can differ.
