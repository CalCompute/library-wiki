---
title: Google Cloud accelerator-optimized machine family (web)
type: source
created: 2026-12-25
updated: 2026-12-25
source_count: 1
tags: [A, B, cloud, gpu, google-cloud, accelerator-optimized, machine-types, vendor-documentation]
elements: [A, B]
origin: web
tier: corporate
citable: yes, attributed
url: https://cloud.google.com/compute/docs/accelerator-optimized-machines
rehost: no
---

# Google Cloud accelerator-optimized machine family (web)

## Citation

Google Cloud. "GPU machines in accelerator-optimized machine family." Compute Engine documentation, last updated 2026-12-17 UTC. https://cloud.google.com/compute/docs/accelerator-optimized-machines. Fetched 2026-12-24; read 2026-12-25. Cached copy: `.cache/web/2026-12-24 Google Cloud accelerator-optimized machine family.md`.

## Bottom line

- The page describes the Compute Engine machine series that have NVIDIA GPUs attached: A5X, A4X Max, A4X, A4, A3, A2, G4 and G2.
- A table gives each GPU model with its machine series, GPU memory, GPUs per instance, network bandwidth, local SSD size and interconnect. The newest row is NVIDIA Vera Rubin (series A5X), with 4 GPUs in an NVL72 domain.
- Each series section lists its consumption options, such as Spot VMs, Flex-start, future reservations and committed use discounts (CUDs).

## Background

Google keeps this page in the documentation for Compute Engine. It is a product guide, not a price list. For prices it links to the pages on accelerator-optimized machine pricing and GPU pricing. The page has sections for each series on machine types, limitations, disk types and the maintenance experience. It has 3,700 lines in the copy.

## Key claims

- "This document describes the Compute Engine instances that have pre-attached NVIDIA GPUs in the accelerator-optimized machine family." (introduction)
- "The accelerator-optimized machine family includes the following machine series: A5X, A4X Max, A4X, A4, A3, A2, G4, and G2." (introduction)
- "The A4 machine series offers machine types with up to 224 vCPUs, and 3,968 GB of memory." (The A4 machine series)
- "Google Cloud bills A3 instances for their attached GPUs, predefined vCPUs, memory, and bundled Local SSD disks." (Pricing and consumption options for A3 instances)
- "Google Cloud bills Hyperdisk and network usage separately from machine type pricing." (Pricing and consumption options for A5X instances)

## Evidence and method

A vendor product document with a hardware table and one section for each machine series. The facts are the vendor's specifications on the date of last update.

## Limits

- The page gives no price. A report that needs a price uses the vendor's pricing pages, such as [Google Cloud Billing Catalog GPU SKUs us-west2 (web)](Google%20Cloud%20Billing%20Catalog%20GPU%20SKUs%20us-west2%20%28web%29.md).
- It is the vendor's own account of its products. A report that cites it names Google in the sentence.
- It does not say which machine types are available in a given region or in California.
- It says nothing about CalCompute.
