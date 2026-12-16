---
title: NASA HECC Cabeus A100 user guide (web)
type: source
created: 2026-12-15
updated: 2026-12-15
source_count: 1
tags: [A, D, nasa, hecc, gpu, a100, pbs, allocation, sbu]
elements: [A, D]
origin: web
tier: primary
citable: yes
url: https://www.nas.nasa.gov/hecc/support/kb/preparing-to-run-on-cabeus-a100-gpu-nodes_686.html
rehost: yes
---

# NASA HECC Cabeus A100 user guide (web)

## Citation

NASA Advanced Supercomputing (NAS) Division, High-End Computing Capability (HECC) Project. "Preparing to Run on Cabeus A100 GPU Nodes." Knowledge base article 686, last updated 14 September 2026. https://www.nas.nasa.gov/hecc/support/kb/preparing-to-run-on-cabeus-a100-gpu-nodes_686.html. Rehosted: `raw/web/2026-12-15 NASA HECC Cabeus A100 user guide.html`, with a Markdown copy beside it. Fetched 2026-12-15. Read 2026-12-15.

## Bottom line

- The Cabeus A100 partition has 128 nodes. Each node has one 64-core AMD EPYC CPU and four NVIDIA A100 GPUs with 80 GB of memory each.
- Users need a separate GPU allocation, counted in standard billing units (SBUs). One hour on one four-GPU A100 node costs 37.86 SBUs.
- A job that uses fewer GPUs can share a node and pay only for the GPUs it uses.

## Background

HECC is NASA's high-end computing project at the NAS facility. This knowledge base article is a short guide to the A100 nodes of the Cabeus cluster. It covers the node configuration, the queues, the GPU allocation and example job requests.

## Key claims

- "An SBU allocation specifically for the GPUs is required to use the GPU resources." (Requesting GPU Allocations)
- "Depending on how you request the GPU resources, your job may be charged the full rate or a fraction of the SBU rate." (Requesting GPU Allocations)
- "You can access the Cabeus Milan A100 compute nodes only through PBS jobs submitted from the CFEs or from pbspl4." (Accessing the CFEs and the mil_a100 nodes)
- "It also allows your job to be charged for only the number of GPUs assigned to your job." (sharing a node)

## Evidence and method

A technical user guide by the system operator. It gives node specifications, queue limits and billing rates.

## Limits

The guide covers the A100 nodes only. It says 350 GH200 nodes are part of Cabeus, and [NASA HECC Cabeus supercomputer page (web)](NASA%20HECC%20Cabeus%20supercomputer%20page%20%28web%29.md) says 804. The guide gives no price in dollars and does not say how to win an allocation. The sections after the queue examples were not read in full.
