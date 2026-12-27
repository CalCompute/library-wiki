---
title: UC Davis HPCCF Hive free access (web)
type: source
created: 2026-12-25
updated: 2026-12-25
source_count: 1
tags: [D, uc-davis, hpc, hive-cluster, free-access, gpu, job-limits]
elements: [D]
origin: web
tier: primary
citable: yes, attributed
url: https://raw.githubusercontent.com/ucdavis/hpccf-docs/main/docs/include/hive-free-access-high.md
rehost: no
---

# UC Davis HPCCF Hive free access (web)

## Citation

UC Davis High Performance Computing Core Facility (HPC@UCD). "Hive free access (high partition)." Include file `docs/include/hive-free-access-high.md` of the HPC@UCD documentation repository on GitHub. https://raw.githubusercontent.com/ucdavis/hpccf-docs/main/docs/include/hive-free-access-high.md. Fetched 2026-12-17; read 2026-12-25. Cached copy: `.cache/web/2026-12-17 UC Davis HPCCF Hive free access.md`.

## Bottom line

- In the `high` partition, every member of `publicgrp` shares access to 128 CPUs, 2000 GB of RAM and 4 NVIDIA A6000 GPUs.
- Each job has a limit of 8 CPUs, 128 GB of RAM, 1 GPU and 30 days of runtime.
- Users reach the resources with `--account=publicgrp --partition=high` on their `srun` or `sbatch` command.

## Background

This file is a text block that the Hive documentation includes on its access page. It states the free tier limits. The Hive page lists who may use the free tier (see [UC Davis HPCCF Hive (web)](UC%20Davis%20HPCCF%20Hive%20%28web%29.md)).

## Key claims

- "In the `high` partition, every member of `publicgrp` has combined access to 128 CPUs, 2000 GB of RAM, and 4 GPUs (NVIDIA A6000s)." (text)
- "30 days (30-00) of runtime" (job limits)
- "You can access these resources by adding `--account=publicgrp --partition=high` to your `srun` or `sbatch` command." (text)

## Evidence and method

A short documentation snippet with numbers.

## Limits

- The file is a fragment. It does not say who is a member of `publicgrp`.
- It gives no date. The fetch date is 2026-12-17.
- It says nothing about CalCompute.
