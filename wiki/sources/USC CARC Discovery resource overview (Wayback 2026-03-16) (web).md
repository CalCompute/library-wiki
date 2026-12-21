---
title: USC CARC Discovery resource overview (Wayback 2026-03-16) (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, D, usc, carc, discovery, hpc, gpu, slurm, university-research-computing, wayback]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://web.archive.org/web/20260316233148id_/https://carc.usc.edu/user-guides/hpc-systems/discovery/resource-overview-discovery
rehost: no
---

# USC CARC Discovery resource overview (Wayback 2026-03-16) (web)

## Citation

University of Southern California (USC), Center for Advanced Research Computing (CARC). "Discovery Resource Overview." User guide page at https://carc.usc.edu/user-guides/hpc-systems/discovery/resource-overview-discovery, "Last updated April 02, 2025." Internet Archive Wayback Machine capture of 2026-03-16: https://web.archive.org/web/20260316233148id_/https://carc.usc.edu/user-guides/hpc-systems/discovery/resource-overview-discovery. Cached copy: `.cache/web/2026-12-19 USC CARC Discovery resource overview (Wayback 2026-03-16).md`. Fetched 2026-12-19. Read 2026-12-19.

## Bottom line

- Discovery is CARC's general-use high-performance computing (HPC) cluster. The page says it has "over 20,000 cores across 500 compute nodes".
- It has six general-use Slurm partitions: main, epyc-64, gpu, oneweek, largemem and debug.
- Its GPU nodes hold six models: L40S, A100 (80 GB and 40 GB), A40, V100 and P100. The table gives memory, cores and peak performance for each.

## Background

CARC is the research computing center of USC in Los Angeles. The page is one of its user guides for HPC systems. It has three parts: Slurm partitions, node specifications and GPU specifications.

The page says the cluster is shared, so jobs have limits on size and duration. It links to a "Running Jobs" page for the limits. This library does not hold that page. [USC CARC Endeavour resource overview (web)](USC%20CARC%20Endeavour%20resource%20overview%20%28web%29.md) and [USC CARC services (web)](USC%20CARC%20services%20%28web%29.md) cover its other systems and services.

## Key claims

- "CARC’s general-use HPC cluster Discovery has over 20,000 cores across 500 compute nodes available for researchers to use." (Discovery Resource Overview)
- "Discovery is a shared resource, so there are limits in place on size and duration of jobs." (Discovery Resource Overview)
- "Long-running jobs (up to 7 days)" for the oneweek partition and "Jobs requiring larger amounts of memory (up to 1.5 TB)" for the largemem partition (1 Slurm partitions)
- The node table lists "epyc-9534" nodes with "L40S" GPUs, 3 GPUs a node, in the gpu partition, and "epyc-7513" nodes with "A100" GPUs, 2 GPUs a node (2 Node specifications)
- The GPU table lists the "L40S" with 48 GB of memory and 91.6 TFLOPS single precision, and the "A100" with 80 GB and 40 GB variants, each at 19.5 TFLOPS single precision (3 GPU specifications)

## Evidence and method

This is the center's own technical documentation. It gives hardware specifications and the intended use of each partition. It gives no usage, queue time or number of users.

## Limits

- The capture is of 2026-03-16 and the page says "Last updated April 02, 2025." The cluster can have changed.
- The page does not say how many GPUs of each model exist, only the GPUs in each node type. The number of nodes in each partition "may change over time."
- It does not state who can get an account, what an allocation costs or how long a wait is.
- It does not rank the GPU models. The table prints single precision (FP32) and double precision (FP64) peak figures only.
