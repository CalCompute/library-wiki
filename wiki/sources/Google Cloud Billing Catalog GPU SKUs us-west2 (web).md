---
title: Google Cloud Billing Catalog GPU SKUs us-west2 (web)
type: source
created: 2026-12-25
updated: 2026-12-25
source_count: 1
tags: [A, B, cloud-pricing, gpu, google-cloud, price-list, api-record]
elements: [A, B]
origin: web
tier: corporate
citable: yes, attributed
url: https://cloudbilling.googleapis.com/v1/services/6F81-5844-456A/skus
rehost: no
---

# Google Cloud Billing Catalog GPU SKUs us-west2 (web)

## Citation

Google Cloud. "Cloud Billing Catalog API: Compute Engine SKUs, GPU resource group, region us-west2 (Los Angeles)." JSON list of 49 SKUs from the `cloudbilling.googleapis.com` endpoint for service `6F81-5844-456A`. Price effective time 2026-12-24T08:00:00Z. https://cloudbilling.googleapis.com/v1/services/6F81-5844-456A/skus. Fetched 2026-12-24; read 2026-12-25. Cached copy: `.cache/web/2026-12-24 Google Cloud Billing Catalog GPU SKUs us-west2.md`.

## Bottom line

- The record lists 49 Google Compute Engine GPU SKUs for the region us-west2, which the SKU names call Los Angeles. It gives a price in US dollars for each SKU.
- On-demand price for one Nvidia H100 80GB GPU is 11.776430 dollars an hour. The Spot (preemptible) price is 1.282500 dollars an hour. The 3-year commitment price is 5.168908 dollars an hour.
- The list covers GPU types from Nvidia Tesla P4 to A4 Nvidia B200, with on-demand, spot, commitment, Dynamic Workload Scheduler (DWS) and calendar-mode SKUs.

## Background

Google publishes this catalog through an API for programs that read cloud prices. The consortium's research saved one answer to the request for the Compute Engine service, and kept the SKUs of the GPU resource group in us-west2. The wiki that fetched the file made the table that this library reads. The JSON file is the authority. Each SKU has a description, a usage type, a unit and a price.

## Key claims

- "Nvidia H100 80GB GPU running in Los Angeles | OnDemand | 11.776430 | hour | 16AA-9113-F2DE" (table row, USD)
- "Nvidia H100 80GB GPU attached to Spot Preemptible VMs running in Los Angeles | Preemptible | 1.282500 | hour | 59CE-B328-B142" (table row, USD)
- "Commitment v1: Nvidia H100 80GB GPU running in Los Angeles for 3 Years | Commit3Yr | 5.168908 | hour | 67D4-A866-1F63" (table row, USD)
- "Nvidia Tesla A100 80GB GPU running in Los Angeles | OnDemand | 4.721945 | hour | 6E55-E398-4915" (table row, USD)
- "Nvidia L4 GPU running in Los Angeles | OnDemand | 0.673224 | hour | 455E-02FE-F1F8" (table row, USD)
- "Spot Preemptible A4 Nvidia B200 (1 gpu slice) running in Los Angeles | Preemptible | 4.870300 | hour | 7982-29BD-5850" (table row, USD)
- "Reserved Nvidia Tesla A100 80GB GPU in Los Angeles | OnDemand | 0.000000 | hour | 8005-A629-F218" (table row, USD)

## Evidence and method

A vendor price catalog record, as a machine-readable list. Every SKU has a `skuId`, a category, `serviceRegions` of `us-west2`, a unit price and an effective time. The catalog shows list prices. It does not show what a customer pays after a contract discount.

## Limits

- The record covers one region and one resource group. Other regions and the CPU, memory and storage SKUs that a GPU instance needs are not in it.
- A price is a vendor list price on the effective date. A report that cites it names Google in the sentence.
- Two SKUs for reserved A100 GPUs show a price of 0.000000. The record does not say why.
- It says nothing about CalCompute.
