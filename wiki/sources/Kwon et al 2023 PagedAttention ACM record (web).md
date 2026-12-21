---
title: Kwon et al 2023 PagedAttention ACM record (web)
type: source
created: 2026-11-28
updated: 2026-11-28
source_count: 1
tags: [A, inference, open-source, vllm, sosp, peer-reviewed, kv-cache]
elements: [A]
origin: web
tier: peer-reviewed
citable: yes
url: https://web.archive.org/web/20250627132959id_/https://dl.acm.org/doi/10.1145/3600006.3613165
rehost: yes
---

# Kwon et al 2023 PagedAttention ACM record (web)

## Citation

Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, Cody Hao Yu, Joseph Gonzalez, Hao Zhang and Ion Stoica. "Efficient Memory Management for Large Language Model Serving with PagedAttention." In SOSP '23: Proceedings of the 29th Symposium on Operating Systems Principles, pages 611 to 626. New York: Association for Computing Machinery (ACM), published Oct. 23, 2023. https://doi.org/10.1145/3600006.3613165. ACM Digital Library record, Internet Archive (Wayback Machine) capture of June 27, 2025: https://web.archive.org/web/20250627132959id_/https://dl.acm.org/doi/10.1145/3600006.3613165. Fetched 2026-11-28. Read 2026-11-28. Cached copy: `.cache/web/2026-11-28 Kwon et al 2023 PagedAttention ACM record (Wayback 2025-06-27).md`.

Full-text copy of the paper, added 2026-12-20: the ACM Digital Library PDF, Internet Archive capture of July 10, 2025, https://web.archive.org/web/20250710074326id_/https://dl.acm.org/doi/pdf/10.1145/3600006.3613165. License: CC BY 4.0, as the paper states. Fetched 2026-12-19. Read 2026-12-20. Copy: [`raw/web/2026-12-19 Kwon et al 2023 SOSP PagedAttention vLLM.md`](../../raw/web/2026-12-19%20Kwon%20et%20al%202023%20SOSP%20PagedAttention%20vLLM.md) (original: `raw/web/2026-12-19 Kwon et al 2023 SOSP PagedAttention vLLM.pdf`). The Markdown copy lost the spaces between words in the two-column pages; the full-text quotations below were checked against the original.

## Bottom line

- This is the ACM venue record of the PagedAttention paper, with the paper's full text as a copy in `raw/web/`. The record confirms that the paper is in the peer-reviewed proceedings of SOSP 2023, pages 611 to 626.
- The abstract presents PagedAttention, a way to manage the key-value (KV) cache memory of a large language model (LLM). It also presents vLLM, a serving system built on PagedAttention.
- The abstract says that vLLM gives 2 to 4 times the throughput of FasterTransformer and Orca at the same latency.
- The full text says that the Orca it tests is the authors' own implementation, because Orca is not public.

## Background

The ACM Symposium on Operating Systems Principles (SOSP) took place Oct. 23 to 26, 2023, in Koblenz, Germany. The ACM Special Interest Group on Operating Systems (SIGOPS) sponsored it. The record gives a paper acceptance rate of 43 of 232 submissions. Authors from UC Berkeley, Stanford University, UC San Diego and an independent researcher wrote the paper. The vLLM project later joined the PyTorch Foundation: [PyTorch Foundation welcomes vLLM (web)](PyTorch%20Foundation%20welcomes%20vLLM%20%28web%29.md). The library also has the arXiv record of the same paper: [Kwon et al 2023 PagedAttention arXiv record (web)](Kwon%20et%20al%202023%20PagedAttention%20arXiv%20record%20%28web%29.md).

## Key claims

- "High throughput serving of large language models (LLMs) requires batching sufficiently many requests at a time. However, existing systems struggle because the key-value cache (KV cache) memory for each request is huge and grows and shrinks dynamically." (Abstract)
- "To address this problem, we propose PagedAttention, an attention algorithm inspired by the classical virtual memory and paging techniques in operating systems." (Abstract)
- "Our evaluations show that vLLM improves the throughput of popular LLMs by 2--4× with the same level of latency compared to the state-of-the-art systems, such as FasterTransformer and Orca." (Abstract)
- "vLLM's source code is publicly available at https://github.com/vllm-project/vllm." (Abstract)
- "SOSP '23 Paper Acceptance Rate 43 of 232 submissions, 19%" (Acceptance Rates)
- "This work is licensed under a Creative Commons Attribution International 4.0 License." (Information)
- From the full text: "revealing that the actual effective memory in previous systems can be as low as 20.4%." (Full text, Section 3, Memory Challenges in LLM Serving)
- From the full text: "Separating logical and physical KV blocks allows vLLM to dynamically grow the KV cache memory without reserving it for all positions in advance, which eliminates most memory waste in existing systems" (Full text, Section 4.2, KV Cache Manager)
- From the full text: "On the ShareGPT dataset, vLLM can sustain 1.7×–2.7× higher request rates compared to Orca (Oracle) and 2.7×–8× compared to Orca (Max), while maintaining similar latencies." (Full text, Section 6.2, Basic Sampling)
- From the full text: "Compared to FasterTransformer, vLLM can sustain up to 22× higher request rates" (Full text, Section 6.2, Basic Sampling)
- From the full text: "this leads to 20–26% higher attention kernel latency, compared to the highly-optimized FasterTransformer implementation." (Full text, Section 7.1, Kernel Microbenchmark)
- From the full text: "Since Orca is not publicly available for use, we implement our own version of Orca." (Full text, Section 6.1, Experimental Setup)

## Evidence and method

The record page gives the abstract, the authors, the reference list, the venue, the DOI, the page range and the licence. The full text is a peer-reviewed conference paper with a full evaluation. It uses OPT models with 13B, 66B and 175B parameters and LLaMA with 13B parameters, on NVIDIA A100 GPUs in Google Cloud Platform A2 instances. The workloads come from the ShareGPT and Alpaca datasets, with request arrival times drawn from a Poisson distribution. The metric is normalized latency, the mean of each request's end-to-end latency divided by its output length. Most runs use 1-hour traces; the OPT-175B runs use 15-minute traces. The paper also gives ablation studies of block size and of swapping against recomputation.

The record page shows three artifact badges: "Artifacts Available", "Artifacts Evaluated & Functional" and "Results Reproduced". At the capture date it gave 373 citations and 23,579 downloads.

## Limits

- The record page shows only the abstract. The full text is in the PDF copy in `raw/web/`.
- The record and the paper give a CC BY 4.0 licence, so the PDF is rehosted in `raw/web/`. The cached record page stays in `.cache/web/`.
- The citation and download counts are from June 27, 2025.
- The paper tests A100 GPUs and the OPT and LLaMA models. It does not test other hardware.
- Orca is not public. The paper compares vLLM with its own implementation of Orca in three versions (Oracle, Pow2 and Max), not with the original system.
- PagedAttention adds 20-26% to the latency of the attention kernel. The paper says that it still improves end-to-end performance.
- The paper does not cover the cost, the access or the governance of GPU compute.
