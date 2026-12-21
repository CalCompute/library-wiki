---
title: UCSC Hummingbird home (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, D, ucsc, hummingbird, condo-cluster, gpu, campus-compute, california]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://hummingbird.ucsc.edu/
rehost: no
---

# UCSC Hummingbird home (web)

## Citation

UC Santa Cruz. "Hummingbird Computational Cluster." Home page, undated; it carries a winter 2026 maintenance banner. https://hummingbird.ucsc.edu/

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 UCSC Hummingbird home.html` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- Hummingbird 2.0 is an open access cluster at UC Santa Cruz, in a UCSC colocation facility since 2023. It has a 10 Gbps campus link for Globus transfers.
- Legacy Hummingbird has 500 Intel cores, 288 AMD cores and one GPU node with 4 NVIDIA Tesla P100 GPUs. Hummingbird 2.0 adds 512 AMD Epyc 9000 cores in 8 nodes.
- Open Access users can use at most 72 cores at once. Researchers can buy dedicated nodes under a condo model.

## Background

The cluster runs AlmaLinux 9 with OpenHPC 3.x and the Slurm scheduler. Both parts share storage, software and configuration.

## Key claims

- "is an open access computational cluster at UC Santa Cruz." (Welcome)
- "1 Intel GPU node that consist of 24 cores/96GBs RAM and 4 nVidia Tesla P100 GPUs" (Legacy Hummingbird components)
- "512 AMD (Epyc® 9000 Series) cores (8 nodes x 64 cores each) with a total of 4096GB RAM (8 x 512GB each node)" (Hummingbird 2.0 components)
- "Open Access users are limited to a maximum of 72 cores in use at any given time" (configuration list)
- "Hummingbird 2.0 is a “condo model” cluster, where researchers can purchase dedicated resources for their projects for project-specific storage and computation." (Hummingbird 2.0 components)

## Evidence and method

- A home page of about 1,100 words, read in full.
- Each storage system is a BeeGFS parallel file system of about 750 TB of usable space. Hummingbird 2.0 connects it at 200 Gbps over InfiniBand.
- The page lists 4 Open Access partitions. They are 5 Instruction nodes, 19 general nodes (128x24), 1 GPU node with 4 GPUs (96x24gpu4) and 1 large-memory node (256x44). Sponsored Access adds a development partition and PI-owned partitions.
- A banner announces a winter maintenance window.

## Limits

- The page gives no price for the condo model.
- The maintenance banner prints the year 2028 in two places and 2026 in others. This library reads it as a typing error and does not use the dates.
- The page lists no GPU in Hummingbird 2.0.
