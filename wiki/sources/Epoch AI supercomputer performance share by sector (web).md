---
title: Epoch AI supercomputer performance share by sector (web)
type: source
created: 2026-12-21
updated: 2026-12-21
source_count: 1
tags: [A, epoch-ai, gpu-clusters, ai-supercomputers, private-sector-share, public-sector, data-insight]
elements: [A]
origin: web
tier: institutional
citable: yes, attributed
url: https://epoch.ai/data-insights/ai-supercomputers-performance-share-by-sector
rehost: no
---

# Epoch AI supercomputer performance share by sector (web)

## Citation

Pilz, Konstantin F., Robi Rahman, James Sanders, Luke Emberson and Lennart Heim. "Private-sector companies own a dominant share of GPU clusters." Epoch AI, Data Insight, 5 June 2025. The page gives its own citation as: Konstantin F. Pilz et al. (2025), "Private-sector companies own a dominant share of GPU clusters". Published online at epoch.ai.

https://epoch.ai/data-insights/ai-supercomputers-performance-share-by-sector. The consortium's wiki fetched it 2026-12-21. Read 2026-12-21. The page says Epoch's work is free to use under a Creative Commons Attribution license, with credit to the source and the authors.

Not rehosted. The file stays in the local cache: `.cache/web/2026-12-21 Epoch AI supercomputer performance share by sector.html` (Markdown copy beside it). Read the original at the address above.

## Bottom line

- A data insight from Epoch AI, a research organization. It reports that the private sector's share of global AI computing capacity grew from 40% in 2019 to 80% in 2025.
- Public-sector clusters grew their total computing power by 1.8 times a year. Private-sector clusters grew theirs by 2.7 times a year.
- As of May 2025, the page gives these shares, each with a 90% confidence interval:
  - public: 9% (5 to 16%);
  - public/private: 11% (5 to 18%);
  - private: 80% (69 to 87%).

## Background

Epoch AI publishes data insights as short notes on one chart from its datasets. This one uses Epoch's GPU Clusters dataset. The same authors describe it in the paper [Pilz et al 2025 trends in AI supercomputers arXiv v1 (web)](Pilz%20et%20al%202025%20trends%20in%20AI%20supercomputers%20arXiv%20v1%20%28web%29.md). The dataset is also listed as [Epoch AI GPU clusters (web)](Epoch%20AI%20GPU%20clusters%20%28web%29.md). The page offers the data as a CSV, updated 18 November 2025.

## Key claims

- "The private sector’s share of global AI computing capacity has grown from 40% in 2019 to 80% in 2025." (opening paragraph)
- "the total installed computing power of public-sector clusters has only increased at 1.8x per year, rapidly outpaced by private-sector clusters, whose total computing power has grown at 2.7x per year." (opening paragraph)
- "As of May 2025, the largest known public AI supercomputer, Lawrence Livermore’s El Capitan, achieves less than a quarter of the computational performance of the largest known industry cluster, xAI’s Colossus." (chart caption)
- "We categorize clusters as public if they were built by academic or government institutions, private if they were built by for-profit companies, and public-private if both types of organizations were involved, or if a government contributed at least 25% of funding to a private project." (Learn more about this graph)
- "Since private clusters are less likely to publicize their details than those built by public organizations, the public share appears higher than its true fraction." (Assumptions and limitations)

## Evidence and method

- The data come from Epoch's GPU Clusters dataset: 728 clusters with dedicated AI accelerators, from 2010 to the present.
- The authors keep 427 clusters that have a known public or private status, a first operational date and a 16-bit performance figure. This includes 76 systems from before 2019.
- For each day from 1 January 2019, they add the 16-bit operations per second of every cluster in operation. They then divide each sector's running total by the overall total.
- They report 90% confidence intervals from 1,000 bootstrap resamples.

## Limits

- The page says the dataset covers about 10-20% of total AI computing capacity as of 2025.
- Companies report less than public bodies, so the public share may be too high (see the key claims).
- The shares are for the world. The page gives no figure for California.
- The data insight and the paper share their authors and their dataset. The page is not an independent check of the paper.
- Ownership does not set access. The paper says that many clusters are open to renters through cloud services.
