---
title: UCSF Wynton queues (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, D, ucsf, wynton, gpu, queues, campus-compute, california]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://wynton.ucsf.edu/hpc/scheduler/queues.html
rehost: no
---

# UCSF Wynton queues (web)

## Citation

UCSF Wynton HPC. "Available Queues." Scheduler documentation web page, undated; it carries a notice dated 2026-01-30. https://wynton.ucsf.edu/hpc/scheduler/queues.html

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 UCSF Wynton queues.html` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- Wynton has six queues. short.q allows 30 minutes and 100 jobs per user.
- long.q allows 2 weeks and has no job quota. member.q gives priority to labs that gave hardware.
- gpu.q covers 235 GPUs on 61 GPU nodes: 88 GPUs on 22 nodes are communal and 147 GPUs on 39 nodes are contributed. Non-contributors get 2 hours on contributed GPU nodes.
- A notice says only public data sets (UCSF P1-P2 classification) may be used on Wynton as of 2026-01-30.

## Background

Wynton is UCSF's shared high-performance computing cluster. This page lists each queue with its limits and purpose.

## Key claims

- "You may only use public data sets (UCSF P1-P2 classification) on Wynton as of 2026-01-30." (notice at top)
- "Quota: 100 (queued or active) jobs per user (all users)" (short.q)
- "Availability: 235 GPUs on 61 GPU nodes (88/22 GPUs/nodes are communal and 147/39 GPUs/nodes are contributed)" (gpu.q)
- "Maximum runtime on contributed GPU nodes: 2 weeks (336 hours) if you are the contributor, otherwise 2 hours" (gpu.q)
- "Quota: Available upon application and approval by the Wynton Steering Committee" (ondemand.q)

## Evidence and method

- A short page of about 870 words, read in full.
- member.q has 20,186 processing units and 7,023 slots. Its quota matches a lab's contributed share, and extra jobs spill over to long.q.
- 4gpu.q covers 28 GPUs on 7 nodes that labs gave. A job takes all four GPUs on a node. The page says only MSG members contributed as of May 2022.
- ondemand.q uses institutionally purchased nodes for scheduled, high-priority work and temporary paid priority access.
- The page gives no GPU model.

## Limits

- The page does not list GPU models or prices.
- The GPU counts match [UCSF Wynton cluster specifications (web)](UCSF%20Wynton%20cluster%20specifications%20%28web%29.md).
- The page does not say how to get an account.
