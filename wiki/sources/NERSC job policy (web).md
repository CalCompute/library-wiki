---
title: NERSC job policy (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, B, D, nersc, perlmutter, qos, charging, queue-limits, allocation]
elements: [A, B, D]
origin: web
tier: primary
citable: yes
url: https://docs.nersc.gov/jobs/policy/
rehost: yes
---

# NERSC job policy (web)

## Citation

National Energy Research Scientific Computing Center (NERSC), Lawrence Berkeley National Laboratory. "QOSes and Charges" (job policy page), NERSC Documentation. Date not stated; the page announces a holiday QOS for December 17, 2026 to January 4, 2027. https://docs.nersc.gov/jobs/policy/

Rehosted: `raw/web/2026-12-17 NERSC job policy.html`, with its Markdown copy beside it. Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- NERSC charges in Node Hours on Perlmutter. The charge factor is 1 for both the GPU and the CPU nodes.
- The regular QOS allows 48 hours and 5,000 queued jobs. The debug QOS is the default, with up to 8 nodes for 0.5 hours.
- The premium QOS costs 2 times the regular rate, then 4 times after a project uses 20 percent of its allocation on premium jobs.
- The overrun QOS is free for projects that have used their allocation. GPU jobs of 128 or more nodes get a 25 percent discount.

## Background

NERSC is the DOE Office of Science's HPC center at Berkeley Lab. This page sets out the quality-of-service (QOS) classes for Slurm jobs on Perlmutter, their limits and their charges. It links to a separate page of examples for each job type.

## Key claims

- "Charge factors on Perlmutter are based on the performance of the Perlmutter nodes and are therefore equal to one." (Charge Factors)
- "Perlmutter GPU and CPU allocations are separate pools that can be used only on the respective resource and cannot be exchanged." (Charge Factors)
- "Perlmutter GPU jobs in the regular QOS using 128 or more nodes are charged at a 25% discount." (Big Job Discount)
- "The charge factor for premium jobs is 2 until a project has used 20 percent of its allocation on premium jobs." (QOS Limits and Charges, footnote 5)
- "will be available from December 17, 2026 to January 4, 2027." (Holiday QOS notice)

## Evidence and method

- A policy page with tables of QOS limits for Perlmutter GPU, CPU and login nodes. A job costs walltime hours times nodes times the QOS factor times the charge factor.
- The page gives worked examples and says shared-QOS jobs pay only for the fraction of the node used.
- The preempt QOS charges 0.25 on GPU nodes and 0.5 on CPU nodes after the first two hours.

## Limits

- The page gives no dollar prices and no eligibility rules. Allocation rules are on other NERSC pages.
- It does not give the GPU model or the node counts. The [NERSC Perlmutter architecture (web)](NERSC%20Perlmutter%20architecture%20%28web%29.md) page covers hardware.
- It says not all of the projected 3,072 CPU nodes are available today.
- The page does not mention artificial intelligence.
