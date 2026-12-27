---
title: CoreWeave pricing (web)
type: source
created: 2026-12-22
updated: 2026-12-22
source_count: 1
tags: [A, B, coreweave, commercial-cloud, pricing, gpu, vendor]
elements: [A, B]
origin: web
tier: corporate
citable: yes, attributed
url: https://www.coreweave.com/pricing
rehost: no
---

# CoreWeave pricing (web)

## Citation

CoreWeave. "CoreWeave Cloud Pricing." CoreWeave website, no date. https://www.coreweave.com/pricing. Fetched 2026-12-22; read 2026-12-22. Cached copy: `.cache/web/2026-12-22 CoreWeave pricing.md`.

## Bottom line

- CoreWeave lists on-demand, spot and inference prices for GPU instances. Most instances hold 8 GPUs.
- On-demand prices per 8-GPU instance: HGX H100 $64.56 an hour, HGX H200 $65.12, HGX B200 $115.04, HGX B300 $150.40 and A100 $33.92. A GB200 NVL72 instance of 4 GPUs costs $55.08.
- Spot prices are lower: $22.24 an hour for an HGX H100 instance and $40.08 for an HGX B200 instance.
- The page lists egress and input/output operations as free.

## Background

CoreWeave sells GPU cloud capacity. Its page has separate tables for GPU instances, storage, networking and other items. A separate source page in this library gives CoreWeave's own 2025 financial filing ([CoreWeave S-1 2025 (web)](CoreWeave%20S-1%202025%20%28web%29.md)).

## Key claims

- "Utilize on-demand GPU instances for additional workloads when you’re not looking for long-term capacity commitments." (GPU instances)
- "Each instance is comprised of 2 GB200 or GB300 Superchips, where each Superchip has 1 Grace CPU and 2 Blackwell GPUs." (Footnote 1)
- "Pricing based on GPUs is exclusively applicable to the CoreWeave inference platform customers." (Footnote 2)
- "CoreWeave Cloud storage usage is calculated in binary gigabytes (GB), where 1 GB is 2³⁰ bytes." (Storage)

## Evidence and method

A vendor price list. Each row gives GPU count, memory, vCPUs, system RAM, local storage and a price. A price per single GPU appears only for inference customers (for example $8.07 an hour for an H100).

## Limits

- A price page shows list prices on the fetch date. It does not show what a customer pays after a contract, a discount or a credit.
- Prices are per instance, not per GPU, except in the inference column. A GB300 on-demand price reads "Contact sales".
- The page does not say which data centers host the instances.
