---
title: SDSC Voyager webinar 2025-10 (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, D, sdsc, voyager, habana-gaudi, nairr-pilot, access, training]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://education.sdsc.edu/training/interactive-data/resources/2025.10-webinar_voyager.pdf
rehost: no
---

# SDSC Voyager webinar 2025-10 (web)

## Citation

Javier Hernandez-Nicolau, Computational Data Scientist, San Diego Supercomputer Center (SDSC). "Voyager 101: Running AI Models on Voyager." Webinar slides, October 14, 2025 (the file path gives 2025.10). https://education.sdsc.edu/training/interactive-data/resources/2025.10-webinar_voyager.pdf

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 SDSC Voyager webinar 2025-10.pdf` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- The slides say Voyager has 42 training nodes with 8 Intel Gaudi cards each and 36 x86 compute nodes. Storage is 3 PB of Ceph and 324 TB of home space.
- Voyager has been in its production phase since June 1. Users request an allocation through the NAIRR Pilot or through ACCESS.
- The slides also teach containers, Kubernetes pods, porting PyTorch code to Gaudi, and running Hugging Face models.

## Background

An SDSC staff member gave this training webinar. The slides cover the system, how to get access and how to run AI jobs. The row listed the date as 2025-10-01. The slides print October 14, 2025.

## Key claims

- "42 Training nodes, each with 8 Intel Gaudi cards" (Voyager system: architecture)
- "NAIRR Pilot program (https://nairrpilot.org/opportunities/allocations)." (How to access Voyager)
- "ACCESS (https://allocations.access-ci.org/) Since June 1st, Voyager is" (How to access Voyager)
- "Home: 324 TB connected to compute via 25Gbe" (Voyager system: architecture)
- "Running in multiple nodes (16 cards or more) requires" (MPI parallelization on Voyager)

## Evidence and method

- Training slides with code examples. A table lists ten science projects that run on Voyager, such as cosmology, cardiac imaging and weather prediction.
- A scaling chart compares Voyager Gaudi1 and Gaudi2 with H100 and MI250X systems on one benchmark.
- The Markdown copy of the slides has broken line order in places. I quote only clean lines.

## Limits

- The slides give no prices and no allocation sizes.
- The slides give June 1 as the start of production and print no year.
- The slide text is terse. Some bullets are split by the PDF layout.
- See the contradiction flag on [SDSC Voyager user guide (web)](SDSC%20Voyager%20user%20guide%20%28web%29.md) about status and storage.
