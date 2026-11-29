---
title: Kwon et al 2023 PagedAttention ACM record (web)
type: source
created: 2026-11-28
updated: 2026-11-28
source_count: 1
tags: [A, inference, open-source, vllm, sosp, peer-reviewed]
elements: [A]
origin: web
tier: peer-reviewed
citable: yes
url: https://web.archive.org/web/20250627132959id_/https://dl.acm.org/doi/10.1145/3600006.3613165
rehost: no
---

# Kwon et al 2023 PagedAttention ACM record (web)

## Citation

Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph Gonzalez, Hao Zhang and Ion Stoica. "Efficient Memory Management for Large Language Model Serving with PagedAttention." In SOSP '23: Proceedings of the 29th Symposium on Operating Systems Principles, pages 611 to 626. New York: Association for Computing Machinery (ACM), published Oct. 23, 2023. https://doi.org/10.1145/3600006.3613165. ACM Digital Library record, Internet Archive (Wayback Machine) capture of June 27, 2025: https://web.archive.org/web/20250627132959id_/https://dl.acm.org/doi/10.1145/3600006.3613165. Fetched 2026-11-28. Read 2026-11-28. Cached copy: `.cache/web/2026-11-28 Kwon et al 2023 PagedAttention ACM record (Wayback 2025-06-27).md`.

## Bottom line

- This is the ACM venue record of the PagedAttention paper. It confirms that the paper is in the peer-reviewed proceedings of SOSP 2023, pages 611 to 626.
- The abstract presents PagedAttention, a way to manage the key-value (KV) cache memory of a large language model (LLM). It also presents vLLM, a serving system built on PagedAttention.
- The abstract says that vLLM gives 2 to 4 times the throughput of FasterTransformer and Orca at the same latency.

## Background

The ACM Symposium on Operating Systems Principles (SOSP) took place Oct. 23 to 26, 2023, in Koblenz, Germany. The ACM Special Interest Group on Operating Systems (SIGOPS) sponsored it. The record gives a paper acceptance rate of 43 of 232 submissions. The library also has the arXiv record of the same paper: [Kwon et al 2023 PagedAttention arXiv record (web)](Kwon%20et%20al%202023%20PagedAttention%20arXiv%20record%20%28web%29.md).

## Key claims

- "High throughput serving of large language models (LLMs) requires batching sufficiently many requests at a time. However, existing systems struggle because the key-value cache (KV cache) memory for each request is huge and grows and shrinks dynamically." (Abstract)
- "To address this problem, we propose PagedAttention, an attention algorithm inspired by the classical virtual memory and paging techniques in operating systems." (Abstract)
- "Our evaluations show that vLLM improves the throughput of popular LLMs by 2--4× with the same level of latency compared to the state-of-the-art systems, such as FasterTransformer and Orca." (Abstract)
- "vLLM's source code is publicly available at https://github.com/vllm-project/vllm." (Abstract)
- "SOSP '23 Paper Acceptance Rate 43 of 232 submissions, 19%" (Acceptance Rates)
- "This work is licensed under a Creative Commons Attribution International 4.0 License." (Information)

## Evidence and method

This is a publisher's record page, not the full paper. It gives the abstract, the authors, the reference list, the venue, the DOI, the page range and the licence. It shows three artifact badges: "Artifacts Available", "Artifacts Evaluated & Functional" and "Results Reproduced". At the capture date it gave 373 citations and 23,579 downloads.

## Limits

- The page shows only the abstract. The library does not hold the full paper text.
- The record gives the paper a CC BY 4.0 licence. The row gives no licence, so the copy stays in `.cache/web/`.
- The citation and download counts are from June 27, 2025.
