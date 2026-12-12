---
title: SDSC TSCC user guide (web)
type: source
created: 2026-12-07
updated: 2026-12-07
source_count: 1
tags: [A, B, D, sdsc, uc-san-diego, tscc, campus-compute, condo-model, recharge, service-units, california]
elements: [A, B, D]
origin: web
tier: institutional
citable: yes
url: https://www.sdsc.edu/systems/tscc/user_guide.html
rehost: no
---

# SDSC TSCC user guide (web)

## Citation

San Diego Supercomputer Center (SDSC). "Triton Shared Computing Cluster: User Guide." SDSC website, no date. https://www.sdsc.edu/systems/tscc/user_guide.html. Cached copy: `.cache/web/2026-12-07 SDSC TSCC user guide.md`. Fetched 2026-12-07. Read 2026-12-07.

## Bottom line

- The Triton Shared Computing Cluster (TSCC) is UC San Diego's campus cluster. It has two programs: condo (researchers buy nodes) and hotel (researchers buy time).
- Condo owners get a yearly allocation of service units (SUs) for five years, from a formula on cores, memory and GPUs. Unused SUs do not roll over.
- The minimum hotel purchase is $352 for UC San Diego users and $563 for other UC users. A free trial gives 250 core-hours for 90 days.

## Background

SDSC publishes this guide for TSCC users. It covers the hardware, access, the file systems, software, allocations, partitions, job charges, the Slurm scheduler and how to cite TSCC. TSCC also has an environment for Controlled Unclassified Information (CUI) under NIST SP 800-171. The condo prices and fees are on [SDSC TSCC condo details (web)](SDSC%20TSCC%20condo%20details%20%28web%29.md).

## Key claims

- "The Triton Shared Computing Cluster (TSCC) is UC San Diego’s campus research High-Performance Computing (HPC) system." (Technical Summary)
- "The system also features a Lustre Parallel File system with a capacity of 2PB and a home file system holding 500TB." (Hardware Specifications)
- "Trial accounts are 250 core-hours valid for 90 days." (Getting a trial account)
- "Hotel computing provides flexibility to purchase time on compute resources without the necessity to buy a node." (Joining the Hotel Program)
- "For UCSD affiliates, the minimum hotel purchase is $352" and "For other UC affiliates, the minimum hotel purchase is $563 (600,000 SUs in min)." (Hotel Allocation)
- "Every year, Condo users receive credit allocations on an annual basis for 5 years based on the number and type of server they have purchased." (Condo Allocation)
- "Note that in hotel there is no differentiation on the type of the GPU used. All GPUs have the same flat charging factor of 30." (Job Charging in Hotel)
- "Users must explicitly acknowledge and sign the CUI/CAD / NIST AUP prior to being granted access to these restricted resources." (Acceptable Use Policy for CUI/CAD / NIST 800-171)
- "Sixteen V100 nodes are the latest addition to the Hotel program." (Available Nodes at TSCC, note 3)

## Evidence and method

A technical user guide. It gives formulas for allocations and job charges, with worked examples. It gives the maximum run time of each partition. Hotel CPU jobs run up to 7 days, condo CPU jobs 14 days and hotel GPU jobs 48 hours.

## Limits

- The guide does not give the total number of nodes, cores or GPUs in TSCC.
- The table of available nodes in the copy shows CPU nodes only. Its note on V100 nodes refers to a GPU row that the copy does not show.
- In the condo charge example, the calculation gives "9,840 SUs", but the result line says "9,888 Service Units". The page does not explain the difference.
- The guide gives the minimum hotel purchase, not a rate per SU.
- The page has no date.
- The source is not rehosted. Its address is above.
