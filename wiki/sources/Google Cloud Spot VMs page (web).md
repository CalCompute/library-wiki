---
title: Google Cloud Spot VMs page (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, B, google-cloud, compute-engine, spot-vms, preemptible, discounts, vendor]
elements: [A, B]
origin: web
tier: corporate
citable: no
url: https://docs.cloud.google.com/compute/docs/instances/spot
rehost: no
---

# Google Cloud Spot VMs page (web)

## Citation

Google Cloud. "Spot VMs," Compute Engine documentation. Web page, docs.cloud.google.com, undated. https://docs.cloud.google.com/compute/docs/instances/spot

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 Google Cloud Spot VMs page.html` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- Spot VMs are Compute Engine virtual machines that use excess capacity. The discount is up to 91% off the on-demand price for many machine types, GPUs, TPUs and Local SSDs.
- Compute Engine can preempt a Spot VM at any time. Spot VMs have no Service Level Agreement.
- Google says Spot VMs suit fault-tolerant work such as batch processing jobs. They do not support the A5X, A4X Max and A4X machine series.

## Background

Google Cloud is a commercial cloud provider. Spot VMs are the successor to preemptible VMs. This documentation page describes the model, its limits, how preemption works and how pricing runs.

## Key claims

- "Use Spot VMs to reduce costs for fault-tolerant workloads," (Introduction)
- "Spot prices give you discounts of up to 91% off of the on-demand price" (Pricing)
- "Due to the preceding limitations, Spot VMs are not covered by any" (Spot VMs limitations)
- "Spot prices can change up to once every day." (Pricing)

## Evidence and method

- A vendor documentation page of about 8,100 words. This page draws on the introduction, the definition, the limitations, the start of the preemption section and the pricing section. The how-to sections were not read in detail.
- The limitations list says the Google Cloud Free Tier credits do not apply to Spot VMs. It says Spot VMs cannot live migrate and do not restart on their own after a host event.
- A preemption sends a notice by a metadata value, then a shutdown signal. Compute Engine stops the VM by default, or deletes it, as the user chooses.
- A stopped Spot VM does not accrue VM charges. Its attached disks still do.

## Limits

- The page gives no actual prices, only the maximum discount. It links to a pricing page.
- The page has no date, and the discount depth can change.
- It does not give preemption rates for GPUs in California.
