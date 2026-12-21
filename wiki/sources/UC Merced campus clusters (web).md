---
title: UC Merced campus clusters (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, D, uc-merced, pinnacles, cenval-arc, hpc, gpu, h200, campus-compute, california]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://ucm-it.github.io/hpc_docs/docs/hpcdocs/HPC-clusters/campus-clusters
rehost: no
---

# UC Merced campus clusters (web)

## Citation

UC Merced Office of Information Technology, Cyberinfrastructure and Research Technologies (CIRT). "HPC Campus Clusters," UC Merced HPC documentation. Date not stated; the page gives dates in 2026. https://ucm-it.github.io/hpc_docs/docs/hpcdocs/HPC-clusters/campus-clusters

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 UC Merced campus clusters.html` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- UC Merced runs the Pinnacles cluster. It is free for all faculty projects.
- Pinnacles has 49 regular-memory CPU nodes and 8 big-memory nodes. It has 20 GPU nodes with 2 GPUs each: 8 with A100, 8 with L40S and 4 with H200 NVL.
- UC Merced faculty PIs request accounts through a service ticket. Student accounts must link to a UC Merced PI.
- The older MERCED cluster has been offline since 9/28/2026.

## Background

The CIRT team in the Office of Information Technology maintains this documentation page. It covers the facility, hardware, accounts, login, storage, queues and software. NSF award 2346744 funds the CENVAL-ARC nodes.

## Key claims

- "The Pinnacles cluster located in the server facility (see Research Facility below) is available for all faculty projects at NO COST!" (Overview note)
- "UC Merced Faculty Principal Investigators (PIs) can request access to Pinnacles cluster." (How to Request a Pinnacles Account)
- "8 GPU nodes with NVIDIA A100 GPUs" (Pinnacles Cluster Hardware Configuration)
- "4 GPU nodes with NVIDIA H200 NVL GPUs" (Pinnacles Cluster Hardware Configuration)
- "| gpu | 3 days | 1 hrs | 2 nodes | 4 |" (Pinnacles Queue Information)
- "As of 9/28/2026, we are no longer accepting any new account applications for the MERCED Cluster." (No longer accepting MERCED Cluster account applications)

## Evidence and method

- A documentation page with hardware tables and queue limits. The public queues run from a 1-hour test queue to 3-day gpu, bigmem and long queues.
- Storage quotas are 70 GB for home and 500 GB each for data and scratch. The facility has about 92 TB of fast scratch and 1.5 PB of long-term storage.
- A storage pilot gives up to 4 TB for each user, with approvals through July 31, 2027.
- The facility, called the Borg Cube, has 400 kW of power at the rack bus and 20 racks.

## Limits

- The page gives no GPU-hour limits. The queue table gives only walltime, node and job-count limits.
- It says the cluster has 6 public queues. The queue table lists nine rows.
- It is free for UC Merced faculty projects. The page does not say if others can use it.
- The page does not describe AI courses or AI policy.
