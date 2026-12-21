---
title: UCSB CSC Pod cluster (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, ucsb, csc, pod, gpu, campus-compute, california]
elements: [A]
origin: web
tier: institutional
citable: yes
url: https://csc.cnsi.ucsb.edu/clusters/pod
rehost: no
---

# UCSB CSC Pod cluster (web)

## Citation

UC Santa Barbara California NanoSystems Institute (CNSI), Center for Scientific Computing (CSC). "POD." Web page, undated. https://csc.cnsi.ucsb.edu/clusters/pod

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 UCSB CSC Pod cluster.html` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- Pod is a 64-node cluster of about 2,600 cores with dual Intel 6148 CPUs and an OmniPath interconnect.
- Its GPU nodes each hold 4 NVIDIA V100 GPUs on NVLink. The node ranges on the page list 13 GPU nodes, or 52 V100 GPUs by this library's count.
- Four large-memory nodes have 1 TB of RAM each. Two nodes serve a short queue with a 2-hour limit.

## Background

The UCSB Center for Scientific Computing runs shared clusters for campus users. A companion page on the center's site says who can use Pod and at what cost.

## Key claims

- "64 node (~2,600 core) dual Intel 6148 CPUs with OmniPath interconnect." (opening line)
- "Node[111-113,116-125] - GPU nodes - 4 NVIDIA 64-bit V100 GPUs connected with NVLink per node / gpu queue" (node list)
- "Node[101-104] - large memory compute nodes (1 TB RAM) dual 20 core 6148s / largemem queue" (node list)
- "Node 56 and 64 - regular compute node / short queue (2 hour time limit for jobs) [node55 is not always up]" (node list)
- "/scratch - 19TB SSD RAID0 scratch (not backed up)" (storage list)

## Evidence and method

- A very short page of about 190 words, read in full.
- Nodes 1-55 and 57-63 are regular compute nodes on the batch queue. Each has dual 20-core 6148 CPUs.
- A GPU development node, pod-gpu, exists. Scratch space is 19 TB of SSD and 70 TB of NVMe, neither backed up.
- The page gives a contact address for the center.

## Limits

- The page gives no eligibility rule, price or access steps. See [UCSB CSC get started (web)](UCSB%20CSC%20get%20started%20%28web%29.md).
- The page does not give the V100 memory size. The get-started page gives V100/40GB.
- > 🔍 Gap: the get-started page counts 15 quad NVIDIA V100/40GB GPU nodes. The node ranges here give 13 GPU nodes. The pages do not explain the difference.
