---
title: SDSC Voyager user guide (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, D, sdsc, voyager, habana-gaudi, kubernetes, nsf, access]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://www.sdsc.edu/systems/voyager/user_guide.html
rehost: no
---

# SDSC Voyager user guide (web)

## Citation

San Diego Supercomputer Center (SDSC), UC San Diego. "User Guide," Voyager. SDSC Systems page, © 2026. https://www.sdsc.edu/systems/voyager/user_guide.html

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 SDSC Voyager user guide.html` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- Voyager is an NSF-funded AI system at SDSC. It has 336 Habana Gaudi training processors in 42 nodes (8 per node). It also has 16 first-generation Habana inference processors in 2 nodes.
- The guide lists 36 standard compute nodes and 1 PB of Ceph storage. Jobs run through Kubernetes with a 48-hour maximum walltime.
- Access is by request to SDSC HPC Consulting. The guide says the system is in a testbed phase, followed by a 2-year allocation phase.

## Background

SDSC operates Voyager with NSF funding. Supermicro and Intel's Habana Labs built it with SDSC. This is the user guide: a technical summary, hardware tables, access, Kubernetes job examples and storage notes.

## Key claims

- "3-year testbed phase will be available to select focused projects, as well as workshops and industry interactions." (Technical Summary, Resource Allocation Policies)
- "To get access to Voyager, please send a request to" (Technical Summary, Resource Allocation Policies)
- "| Habana Gaudi processors | 336 |" (Technical Details)
- "| Gaudi | 48 hrs | 42 | *vgr-[2-4]-[01-06],vgr-[6-9]-[01-06]* | *Training* |" (Running Jobs, Usage Guidelines)
- "There are currently no limits set on Voyager resources." (Running Jobs, Usage Guidelines)

## Evidence and method

- A user guide with a hardware table, partition limits and sample Kubernetes YAML files. Users log in with ssh keys that they send to SDSC support.
- Each Gaudi training processor has 32 GB of memory. The interconnect gives 6 by 400 Gb/s for each node.
- The software list includes TensorFlow and PyTorch through Habana tools, and the cnvrg.io machine-learning platform.

## Limits

> ⚠️ Contradiction: this guide says "Current Status: Testbed Phase" and gives 1 PB of Ceph storage. [SDSC Voyager webinar 2025-10 (web)](SDSC%20Voyager%20webinar%202025-10%20%28web%29.md) says Voyager has been in production since June 1 and lists 3 PB of Ceph. The guide may be out of date.

- The guide gives no prices and no allocation sizes.
- It says the resource limits will follow an early-user evaluation. No limits are set.
