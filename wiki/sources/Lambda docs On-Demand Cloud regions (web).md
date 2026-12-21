---
title: Lambda docs On-Demand Cloud regions (web)
type: source
created: 2026-12-14
updated: 2026-12-14
source_count: 1
tags: [A, D, lambda, commercial-cloud, regions, california, gpu, vendor]
elements: [A, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://docs.lambda.com/public-cloud/on-demand/
rehost: no
---

# Lambda docs On-Demand Cloud regions (web)

## Citation

Lambda. "On-Demand Cloud (ODC)." Lambda Docs, Public Cloud. https://docs.lambda.com/public-cloud/on-demand/. The page states "As of December 2025" for its instance table and gives no date of its own. Fetched 2026-12-14; read 2026-12-14. Cached copy: `.cache/web/2026-12-14 Lambda docs On-Demand Cloud regions (web).md`.

## Bottom line

- Lambda On-Demand Cloud (ODC) rents Linux virtual machines with GPUs: B200, GH200, H100, A100, A10, A6000, V100 and RTX 6000.
- Lambda hosts ODC in 15 regions. Two are in California: `us-west-1` ("California, USA") and `us-west-4` ("S. California, USA").
- Lambda "prohibits cryptocurrency mining on ODC instances".

## Background

Lambda is a company that rents GPU cloud capacity. This page of its documentation describes ODC: the instance types, the base images, storage, network, the regions and how to manage instances. It is vendor documentation, not an independent audit.

## Key claims

- "On-Demand Cloud (ODC) provides on-demand access to Linux-based, GPU-backed virtual machine instances." (Overview)
- "Each instance you create is tied to a specific geographical region." (Instance types)
- "Not every instance type will be available in every region." (Regions)
- "As of December 2025, ODC offers the following instance types:" The table lists, for example, the B200 with 1, 2, 4 or 8 GPUs of 180 GB each, and the H100 SXM with 1, 2, 4 or 8 GPUs of 80 GB each (Instance types).
- "us-west-1 | California, USA" and "us-west-4 | S. California, USA" (Regions table). The other regions are in Japan, India, Germany, Israel, Virginia, Washington DC, Illinois, Texas, Arizona and Utah.
- "Lambda prohibits cryptocurrency mining on ODC instances." (Warning, Instance types)
- "Filesystems are billed per GB used per month, in increments of one hour." (Storage, Billing)

## Evidence and method

A vendor documentation page. It gives instance types, GPU memory, core counts, memory and root volume sizes. It gives no prices for instances and no number of GPUs on offer in a region.

## Limits

- The page does not say which instance types each region offers. It says that they differ.
- It gives no prices for instances. For filesystem prices it points to another page that this library does not hold.
- The page does not name the city or the operator of the data center of a region.
- The source is not rehosted. Its address is above.
