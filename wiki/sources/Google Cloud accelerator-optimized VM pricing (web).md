---
title: Google Cloud accelerator-optimized VM pricing (web)
type: source
created: 2026-12-22
updated: 2026-12-22
source_count: 1
tags: [A, B, google-cloud, commercial-cloud, pricing, gpu, vendor]
elements: [A, B]
origin: web
tier: corporate
citable: yes, attributed
url: https://cloud.google.com/products/compute/pricing/accelerator-optimized
rehost: no
---

# Google Cloud accelerator-optimized VM pricing (web)

## Citation

Google Cloud. "Accelerator-optimized pricing." Compute Engine pricing, Google Cloud website, no date. https://cloud.google.com/products/compute/pricing/accelerator-optimized. Fetched 2026-12-22; read 2026-12-22. Cached copy: `.cache/web/2026-12-22 Google Cloud accelerator-optimized VM pricing.md`.

## Bottom line

- The page prices Compute Engine VMs that have GPUs attached, by the hour. It gives on-demand, DWS Flex-start, DWS Calendar Mode, Spot and committed-use prices.
- For an 8-GPU a3-highgpu-8g (NVIDIA H100) VM, the on-demand price is $88.49 an hour. The 1-year committed-use price is $61.38 and the 3-year price is $38.86.
- The 8-GPU a3-ultragpu-8g (H200) VM is $84.81 an hour. The a4-highgpu-8g (B200) VM has no standard price listed (N/A) and a Flex-start price of $64.44.
- A 1-GPU a2-highgpu-1g (A100) VM is $3.67 an hour.
- These machine types are not eligible for sustained use discounts or flexible committed use discounts.

## Background

Google Cloud is one of the three large public clouds. The fetched page is long. It also prices GPU attachment, RTX virtual workstations, premium images and disks. A region list on the page includes Los Angeles (us-west2) and Oregon (us-west1).

## Key claims

- "The GPU-accelerated machines are billed for their attached GPUs, predefined vCPU, memory, and bundled Local SSD storage (if applicable)." (GPU-accelerated machines pricing)
- "These machine types are not eligible for sustained use discounts or flexible committed use discounts." (GPU-accelerated machines pricing)
- "Compute Engine charges for usage based on the following price sheet." (Accelerator-optimized pricing)
- "If you pay in a currency other than USD, the prices listed in your currency on Cloud Platform SKUs apply." (Accelerator-optimized pricing)

## Evidence and method

A price sheet. Each row gives machine type, GPU, GPU count, vCPUs, memory, SSD and six price columns.

## Limits

- A price page shows list prices on the fetch date. It does not show what a customer pays after a contract, a discount or a credit.
- The fetched copy does not tie each machine type to a region. The page's region lists are general.
- The a2 and a3 rows include a Spot column that reads higher than the DWS Flex-start column. The page gives no explanation.
