---
title: SLAC S3DF batch compute (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, D, slac, s3df, slurm, gpu, h200, a100, l40s, allocation]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://raw.githubusercontent.com/slaclab/sdf-docs/prod/batch-compute.md
rehost: no
---

# SLAC S3DF batch compute (web)

## Citation

SLAC National Accelerator Laboratory. "Batch Compute," S3DF documentation. Date not stated. GitHub repository slaclab/sdf-docs. https://raw.githubusercontent.com/slaclab/sdf-docs/prod/batch-compute.md

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 SLAC S3DF batch compute.txt` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- S3DF has seven Slurm partitions. Four have GPUs. Hopper has 3 nodes with 4 or 8 NVIDIA H200 GPUs a node. Ampere has 42 nodes with 4 A100 (40 GB) GPUs. Ada has 19 nodes with 10 L40S GPUs. Turing has 27 nodes with 10 GeForce 2080Ti GPUs.
- The CPU partitions are torino (52 nodes), roma (131 nodes) and milano (270 nodes).
- A facility owns resources in S3DF, usually by buying hardware. A repo draws from the facility's allocation. Preemptable jobs use idle cycles.

## Background

This page of the S3DF documentation explains how SLAC users submit Slurm jobs. It defines facilities, repos, partitions and accounts, and it lists the clusters.

## Key claims

- "within S3DF, but resources can also be assigned by SLAC." (Clusters and Repos)
- "A Repo needs a compute allocation on a cluster before it can run jobs" (Partitions & Accounts, Repos with a 0% allocation, or none)
- "| ampere | AMD Rome 7542 | 112 (hyperthreaded) | 952 GB | Tesla A100 (40GB) | 4 | 14 TB | 42 |" (Batch Clusters)
- "| ada | AMD Genoa 9454 | 72 (hyperthreaded) | 702 GB | NVIDIA L40S | 10 | 21 TB | 19 |" (Batch Clusters)
- "| turing | Intel Xeon Gold 5118 | 40 (hyperthreaded) | 160 GB | NVIDIA GeForce 2080Ti | 10 | 300 GB | 27 |" (Batch Clusters)

## Evidence and method

- A technical documentation page with a cluster table. A repo can run in three modes: a reservation, an allocation within quota, or preemptable. Preemptable jobs can end when higher-priority jobs need the nodes.
- Normal jobs of a facility that exceeds its allocation on a cluster are held. Preemptable jobs are not held.
- Eight-GPU hopper nodes accept normal jobs only from facilities that bought them.

## Limits

- The page gives no prices. It does not say how an outside user becomes a facility or gets an allocation.
- The page does not state which users may use the preemptable mode.
- It states no date. The cluster table may change.
- The page does not mention artificial intelligence.
