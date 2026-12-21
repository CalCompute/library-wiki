---
title: Google Cloud GPU machine types page (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, google-cloud, compute-engine, gpu, a3, a4, h200, b200, vendor]
elements: [A]
origin: web
tier: corporate
citable: no
url: https://docs.cloud.google.com/compute/docs/gpus
rehost: no
---

# Google Cloud GPU machine types page (web)

## Citation

Google Cloud. "GPU machine types," Compute Engine documentation. Web page, docs.cloud.google.com, undated. https://docs.cloud.google.com/compute/docs/gpus

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 Google Cloud GPU machine types page.html` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- The page lists the NVIDIA GPU models that Google Compute Engine offers. They run from the older N1 series to the A5X series, which uses NVIDIA Vera Rubin.
- A comparison chart gives GPU memory, bandwidth and interconnect for each series. For example, A3 Ultra has H200 GPUs with 141 GB of memory, and A4 has B200 GPUs with 180 GB.
- The page gives four ways to get GPU capacity: Flex-start VMs, reservations, Spot VMs and unreserved on-demand capacity. For A5X, A4X Max and A4X, only future reservations for capacity blocks work.

## Background

Google Cloud is a commercial cloud provider. This is product documentation for its GPU instances. It links to a separate page of GPU regions and zones and to pricing pages.

## Key claims

- "The later generation A series are ideal for pre-training and fine-tuning foundation models that involves large clusters of accelerators, while the A2 series can be used for training smaller models and single host inference." (Overview)
- "Use unreserved on-demand capacity only if your workload can't use reservations," (Consumption options)
- "on-demand capacity isn't available for A5X, A4X Max, A4X, A4, and A3 Ultra" (Consumption options)

## Evidence and method

- A vendor documentation page of about 13,000 words. This page draws on the overview, the consumption options, the A3 section and the general comparison chart. The per-series sections and the performance tables were not read in detail.
- The general comparison chart covers the A5X, A4X Max, A4X, A4, A3, A2, G4, G2 and N1 series.
- The consumption section says Flex-start VMs suit work that runs up to seven days. Spot VMs suit fault-tolerant, checkpointed work.
- All specifications are the vendor's own claims.

## Limits

- The page gives no prices. It links to a pricing page.
- The page has no date, and the product line changes often.
- It does not state where each GPU type runs. See the Google Cloud GPU regions and zones page in this library.
