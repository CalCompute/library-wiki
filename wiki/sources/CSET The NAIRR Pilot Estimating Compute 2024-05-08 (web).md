---
title: CSET The NAIRR Pilot Estimating Compute 2024-05-08 (web)
type: source
created: 2026-12-07
updated: 2026-12-07
source_count: 1
tags: [A, D, cset, nairr, compute-capacity, flops, gpu, allocations, supercomputers]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://cset.georgetown.edu/article/the-nairr-pilot-estimating-compute/
rehost: no
---

# CSET The NAIRR Pilot Estimating Compute 2024-05-08 (web)

## Citation

Kyle Miller and Rebecca Gelles. "The NAIRR Pilot: Estimating Compute." Center for Security and Emerging Technology (CSET), Georgetown University, blog post, May 8, 2024; updated Aug. 19, 2024. https://cset.georgetown.edu/article/the-nairr-pilot-estimating-compute/. Cached copy: `.cache/web/2026-12-07 CSET The NAIRR Pilot Estimating Compute 2024-05-08.md`. Fetched 2026-12-07. Read 2026-12-07.

## Bottom line

- CSET estimates that the six initial computing resources of the National Artificial Intelligence Research Resource (NAIRR) Pilot have about 3.77 exaFLOPS of capacity. That equals about 5,000 NVIDIA H100 GPUs.
- The compute allocated to AI projects is about 3.2 yottaFLOPs (3.26 in the summary). This is enough to train a model like GPT-3.5 once, but not GPT-4.
- The authors call the pilot "a significant first step" but "a fraction" of industry compute.

## Background

CSET is a research center in Georgetown University's Walsh School of Foreign Service. The post looks at the six resources of the pilot as of April 2024. They are Summit, Frontera, Delta, Lonestar6, the Argonne Leadership Computing Facility (ALCF) AI Testbed and Neocortex. The post spells the testbed "ACLF". The authors convert all hardware figures to half precision and multiply by allocated hours. The calculations are on the CSET GitHub.

## Key claims

- "We find that the total compute capacity of the initial resources is roughly 3.77 exaFLOPS, the equivalent of approximately 5,000 H100 GPUs (using the tensor cores optimal for AI)." (summary)
- "Factoring in the amount of time these resources are available for use, we find that the overall compute allocated is roughly 3.26 yottaFLOPs." (summary)
- "Most resources are not available for year-round use; many are already near capacity and are used for non-AI research, but can be allocated for short-term AI projects through the NAIRR." (introduction)
- "This includes approximately 27,500 CPUs, 29,000 GPUs, and six specialized systems designed for AI workloads." Projects have access for about 3.3 million GPU or node hours. "Note that 750,000 of these GPU/node hours were not designated for specific systems, and therefore we omit them from our calculations." (NAIRR Pilot Compute)
- Summit, Frontera and Delta "make up about 87.5%, 4.5%, and 4% of the overall compute capacity, respectively." (NAIRR Pilot Compute)
- "This suggests that overall NAIRR compute, while significant, is not at the scale of major technology companies—a gap that is even more pronounced when compared to individual NAIRR resources." (NAIRR Pilot Compute)
- "Training some large models with NAIRR resources is possible but only at the scale of a few times per year, suggesting that broad access to compute resources for researchers is still limited." (Conclusion)
- "Ultimately, the extent to which the NAIRR pilot helps close the gap between well-resourced companies and more resource-constrained organizations and academic institutions remains an open question." (Conclusion)

## Evidence and method

An analysis blog post from a university research center. It takes hardware figures from the NAIRR Pilot website, system vendors and TechPowerUp. It takes allocated hours from the NAIRR allocations page and training compute from the Epoch AI database. It converts all figures to half precision and assumes full use of the hardware. It lists five limits of its own method.

## Limits

- The figures are for the six resources of April 2024. The pilot grew to "more than 50 available resources" by March 2026 ([NAIRR 2026 Annual Meeting Final Report (web)](NAIRR%202026%20Annual%20Meeting%20Final%20Report%20%28web%29.md)). The post does not count partner cloud or company resources.
- The post gives two figures for allocated compute: "3.26 yottaFLOPs" in the summary and "roughly 3.2 yottaFLOPs" in the text.
- The post assumes full hardware use. The authors say: "Our calculations assume full utilization of the NAIRR hardware, but this is uncommon."
- The post gives October 2024 as the end of service for Summit. The NSF two-year update still lists Summit as a pilot resource ([NSF NAIRR 2-Year Progress Update (web)](NSF%20NAIRR%202-Year%20Progress%20Update%20%28web%29.md)).
- The industry GPU counts in the post come from trade press and a company statement. This page does not quote them.
- The source is not rehosted. Its address is above.
