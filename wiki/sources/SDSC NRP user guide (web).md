---
title: SDSC NRP user guide (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, D, sdsc, nrp, nautilus, kubernetes, allocation, access]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://sdsc.edu/systems/nrp/user_guide.html
rehost: no
---

# SDSC NRP user guide (web)

## Citation

San Diego Supercomputer Center (SDSC), UC San Diego. "User Guide," National Research Platform. SDSC Systems page, © 2026. https://sdsc.edu/systems/nrp/user_guide.html

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 SDSC NRP user guide.html` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- NRP is an NSF Category II system run jointly by SDSC, the Massachusetts Green High Performance Computing Center and the University of Nebraska-Lincoln.
- Users reach it through Nautilus with institutional credentials and run jobs with Kubernetes.
- The allocation policy is a 3-year prototype phase and then a 2-year allocation phase. Interested parties contact the SDSC Help Desk.

## Background

This is the SDSC user guide for NRP. It has a technical summary, hardware tables, access steps, scheduling, storage, composable systems and software.

## Key claims

- "3 year prototype phase" (Technical Summary, Resource Allocation Policies)
- "Followed by 2 year allocation phase" (Technical Summary, Resource Allocation Policies)
- "Interested parties may contact the SDSC Help Desk" (Technical Summary, Resource Allocation Policies)
- "NRP allows users to use their institutional credentials via federated logon (CILogin) for access to Nautilus." (System Access and Project Management)
- "Users are responsible for backing up all important data" (Storage)

## Evidence and method

- A user guide with the NRP HPC and FP32 hardware tables. It says all resources are available through Kubernetes and users can bring their own containers.
- It says NRP supports composable systems that join GPUs, FPGAs and NVMe storage in a custom set for one project.
- It gives storage as 3 Ceph clusters and 8 data federation caches.

## Limits

> ⚠️ Contradiction: the hardware table of this guide lists 1 HGX A100 server. [SDSC NRP system architecture (web)](SDSC%20NRP%20system%20architecture%20%28web%29.md) lists 8.

- The guide gives no rates, quotas or job limits.
- The allocation phases have no dates. A reader cannot tell which phase NRP is in now.
- The guide sends readers to the Nautilus documentation for the access steps.
