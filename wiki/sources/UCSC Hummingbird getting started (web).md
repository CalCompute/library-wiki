---
title: UCSC Hummingbird getting started (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, D, ucsc, hummingbird, slurm, campus-compute, california]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://hummingbird.ucsc.edu/getting-started/
rehost: no
---

# UCSC Hummingbird getting started (web)

## Citation

UC Santa Cruz. "Getting Started." Hummingbird Computational Cluster user guide, web page, undated. https://hummingbird.ucsc.edu/getting-started/

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 UCSC Hummingbird getting started.html` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- Hummingbird users log in with a campus CruzID and Gold password. Off-campus users need the campus VPN.
- The cluster has three public partitions, 128x24, 256x44 and 96x24gpu4. One job can use at most 72 cores, which is 3 nodes.
- Users must submit work through Slurm and run nothing on the login node. The page says the center does not back up user data.

## Background

Hummingbird is an open access computational cluster at UC Santa Cruz. This guide covers logging in, storage, software modules and Slurm job scripts.

## Key claims

- "Hummingbird uses your campus CruzID and Gold password." (Logging in to Hummingbird)
- "If you are off campus, you will be required to use Campus VPN to connect to Hummingbird." (Logging in to Hummingbird)
- "WE DO NOT BACK UP YOUR DATA!" (Storage on the cluster)
- "There are three public partitions (also called queues) on HB: 128×24, 256×44, and 96x24gpu4." (HB Partitions)
- "Single Jobs are allowed to use a maximum of 72 cores (eg – 3 nodes)." (HB Partitions)

## Evidence and method

- A long how-to page of about 3,600 words, read through the Slurm submission examples. Later sections on parallel and array jobs are not covered here.
- Storage has three areas: /home, /groups for courses and other groups, and /scratch.
- A partition name gives memory and cores: 128x24 means 128 GB of RAM and 24 cores. 256x44 is one node with more memory.
- Two larger-memory PI-owned partitions, 256x20 and 1024x28, are open on request, and the owner has priority.
- The page asks users to give every job a wall-clock limit. Intel compilers are not available.

## Limits

- The page gives no GPU model or count. The home page lists 4 Tesla P100 GPUs in one node.
- The page gives no price and no rule for who can get an account beyond a CruzID.
- The page does not mention artificial intelligence, apart from general software for sciences.
