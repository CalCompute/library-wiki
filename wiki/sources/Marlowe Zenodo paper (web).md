---
title: Marlowe Zenodo paper (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, D, stanford, marlowe, h100, dgx, campus-compute, california]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://zenodo.org/records/14751899/files/marlowe.pdf
rehost: no
---

# Marlowe Zenodo paper (web)

## Citation

Craig Kapfer, Kurt Stine, Chris Mentzel, Balasubramanian Narasimhan and Emmanuel J. Candes (Stanford University). "Marlowe: Stanford’s GPU-based Computational Instrument." Technical report, January 27, 2025. Zenodo, DOI 10.5281/zenodo.14751899. https://zenodo.org/records/14751899/files/marlowe.pdf

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 Marlowe Zenodo paper.pdf` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- Marlowe is Stanford's shared GPU cluster. It came online in fall 2024.
- It is an NVIDIA DGX H100 SuperPOD with 31 nodes, 248 H100 GPUs and 2.5 PB of Lustre storage.
- Access is through an approved-PI model with an application and annual reviews. Large projects get extra suitability and scientific reviews.

## Background

Stanford Data Science and Stanford Research Computing wrote this short technical report. It describes the system, its operating principles and its place in Stanford's computing. The Offices of the President and Provost funded Marlowe.

## Key claims

- "It comprises 31 NVIDIA H100 nodes, collectively providing 248 NVIDIA H100" (2.1 Hardware Configuration)
- "GPU: 8x NVIDIA H100 80GB GPUs" (2.1 Hardware Configuration)
- "Access to Marlowe is managed through an approved PI model, requiring an application process and annual reviews to" (3 Operating Principles)
- "Scientists in Stanford Data Science are available to conduct suitability reviews and also help design code and work-" (4 Discussion)

## Evidence and method

- A four-page technical report from the operators. Each node has two Intel Xeon Platinum 8480C CPUs, 2 TB of memory and 400 Gbps InfiniBand links.
- The report ran the High-Performance Linpack (HPL) benchmark on up to 30 nodes. It says the result would have ranked 86th on the June 2024 Top500 list.
- The software stack uses Slurm, Apptainer containers and Open OnDemand.

## Limits

- The report gives no prices, no allocation sizes and no eligibility beyond "the Stanford community" and an approved PI.
- It gives no queue limits.
- It does not say whether people outside Stanford can use Marlowe.
- The report is a self-description by the operators. It has no outside review.
