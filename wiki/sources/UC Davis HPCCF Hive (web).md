---
title: UC Davis HPCCF Hive (web)
type: source
created: 2026-12-25
updated: 2026-12-25
source_count: 1
tags: [A, B, D, uc-davis, hpc, hive-cluster, gpu, h100, a100, condo-model]
elements: [A, B, D]
origin: web
tier: primary
citable: yes, attributed
url: https://raw.githubusercontent.com/ucdavis/hpccf-docs/main/docs/hive/index.md
rehost: no
---

# UC Davis HPCCF Hive (web)

## Citation

UC Davis High Performance Computing Core Facility (HPC@UCD). "Hive." Page `docs/hive/index.md` of the HPC@UCD documentation repository on GitHub. https://raw.githubusercontent.com/ucdavis/hpccf-docs/main/docs/hive/index.md. Fetched 2026-12-17; read 2026-12-25. Cached copy: `.cache/web/2026-12-17 UC Davis HPCCF Hive.md`.

## Bottom line

- Hive is a centrally managed cluster with standard hardware. It has 20 core nodes, each with 128 CPU cores, 2 TB of RAM and 5 NVIDIA A6000 GPUs.
- The `low` partition adds 4 NVIDIA H100, 8 NVIDIA A100 and 4 NVIDIA A6000 GPUs that research groups paid for. Others use them when the groups do not.
- UC Davis staff, faculty and graduate students have free access. Sponsors can buy cores and storage or contribute nodes.

## Background

The page says Hive was built to give more people on campus access to high performance computing. It uses the Quobyte parallel file system. The free access list comes from an included file, which the copy does not expand. The page links to the rates for Hive and a graduate teaching node.

## Key claims

- "The core of Hive consists of 20 nodes, each with 128 CPU cores and 2 TB of RAM, and 5x NVIDIA A6000s for general use." (Hive Hardware)
- "As of September 22nd, 2025, there are a total of 6,720 CPU cores and 61 TiB of RAM." (Hive Hardware)
- "In the `low` partition, there are 4x NVIDIA H100 GPUs, 8x NVIDIA A100 GPUs, and 4x NVIDIA A6000s that can be used when not in-use by the PI groups that paid for them." (Hive Hardware)
- "UC Davis staff, faculty, and graduate students are entitled to free access to:" (Access to Hive)
- "Contributors receive priority access to the amount of resources that they have purchased through the `high` partition." (Access to Hive)
- "Finally, Hive has a node available for use in graduate teaching." (Access to Hive)

## Evidence and method

A facility's own documentation page. It gives hardware counts and access rules as of Sept. 22, 2025.

## Limits

- The list of free resources is an include line (`-8<- "docs/include/hive-free-access.md"`) in the copy. See [UC Davis HPCCF Hive free access (web)](UC%20Davis%20HPCCF%20Hive%20free%20access%20%28web%29.md) for the high partition limits.
- It does not list rates. It links to them.
- It says nothing about CalCompute.
