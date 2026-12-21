---
title: UCSF ARS infrastructure success stories (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, B, ucsf, corehpc, gpu, clinical-ai, foundation-model, health, california]
elements: [A]
origin: web
tier: institutional
citable: yes, attributed
url: https://ars.ucsf.edu/infrastructure-success-stories
rehost: no
---

# UCSF ARS infrastructure success stories (web)

## Citation

UC San Francisco, Academic Research Services (ARS). "Infrastructure Success Stories." Web page, no date given. The one story on the page is dated Nov. 21, 2025. https://ars.ucsf.edu/infrastructure-success-stories. Read 2026-12-19. Cached copy: `.cache/web/2026-12-19 UCSF ARS infrastructure success stories.html`, with a Markdown copy beside it.

## Bottom line

- The page reports that a UCSF researcher trained UCSF-GPT, a 1.3 billion-parameter clinical foundation model, in under 11 hours on the CoreHPC GPU cluster. The same training took eight to 10 months on Wynton, UCSF's CPU-based environment.
- It reports a throughput of 1.2 million tokens per second. It reports 68 billion tokens of de-identified clinical notes, radiology reports and open-access biomedical literature.
- UCSF ARS manages CoreHPC.

## Background

The page is on the ARS site and features projects that its infrastructure teams supported. The researcher is at the Bakar Computational Health Sciences Institute (BCHSI). The library holds the service page of the cluster: [UCSF ARS high-performance computing CoreHPC (web)](UCSF%20ARS%20high-performance%20computing%20CoreHPC%20%28web%29.md).

## Key claims

- "UCSF-GPT is a new multimodal AI model built at UCSF and trained entirely on de-identified medical information (clinical notes and medical research), not on internet text like ChatGPT and most other AI tools." (UCSF CoreHPC Accelerates UCSF-GPT Training)
- "Dr. Vashisht trained the UCSF-GPT base model on CoreHPC’s multi-node H200 cluster, leveraging eight GPUs per node connected via NVLink and NCCL-based communication for gradient synchronization." (The Approach)
- "It sustained a throughput of 1.2 million tokens per second, on par with industry-standard AI platforms." (Results)
- "Training time: Reduced from eight to 10 months to under 11 hours" (Results)
- "CoreHPC, managed by UCSF Academic Research Services, is the university's high-performance computing environment designed to support large-scale data processing, AI-driven research, and compute-intensive scientific workloads." (About CoreHPC)

## Evidence and method

A success story on the operator's site. It is a body's account of itself, with quotations from the researcher. The comparison is between two different systems, a CPU environment and a GPU cluster.

## Limits

- No outside party reviewed the figures.
- The page gives no cost, queue time or access rule for CoreHPC.
- It gives no figure for energy or water use.
