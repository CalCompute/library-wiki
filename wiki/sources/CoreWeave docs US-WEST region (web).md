---
title: CoreWeave docs US-WEST region (web)
type: source
created: 2026-12-14
updated: 2026-12-14
source_count: 1
tags: [A, coreweave, commercial-cloud, regions, california, gpu, vendor]
elements: [A]
origin: web
tier: corporate
citable: yes, attributed
url: https://docs.coreweave.com/platform/regions/us-west
rehost: no
---

# CoreWeave docs US-WEST region (web)

## Citation

CoreWeave. "US-WEST." CoreWeave Docs, Regions and Availability Zones, page last modified 2026-04-17. https://docs.coreweave.com/platform/regions/us-west. Fetched 2026-12-14; read 2026-12-14. Cached copy: `.cache/web/2026-12-14 CoreWeave docs US-WEST region (web).md`.

## Bottom line

- CoreWeave lists 13 availability zones in its US-WEST super region, in Oregon, Nevada, Arizona, Washington, Colorado and California.
- One zone is in California: US-WEST-08A, a Dedicated Access zone "reserved for select customers". The page gives no instance types for it.
- Six zones are General Access, "available to all customers". Seven are Dedicated Access.

## Background

CoreWeave is a company that rents GPU cloud capacity. This page of its documentation describes each availability zone (AZ) of the US-WEST super region. For each General Access zone it lists GPU instance types, CPU instance types, whether AI Object Storage is on offer, and network address ranges. The page is vendor documentation, not an independent audit.

## Key claims

- "Availability Zones in the CoreWeave US-WEST super region, including locations in Oregon and Nevada and access tiers." (page summary)
- "This is a Dedicated Access zone located in California, USA. It is reserved for select customers." (US-WEST-08A)
- "This is a General Access zone located in Nevada, USA. It is available to all customers." (RNO2A)
- GPU instances in RNO2A: H100 (InfiniBand), L40, GH200 and A100 (Instances and AI Object Storage table, RNO2A).
- GPU instances in US-WEST-09B, a General Access zone in Washington: B200 (InfiniBand), H100 (InfiniBand) and RTX PRO 6000 Blackwell Server Edition (High Memory) (Instances and AI Object Storage table, US-WEST-09B).

## Evidence and method

A vendor documentation page. It gives the access tier and the state of each zone. It gives the address ranges and speed test addresses of the General Access zones. It states no number of GPUs, no price and no capacity.

## Limits

- The page does not give the city of any zone or the number of GPUs in it.
- It does not say who the "select customers" of a Dedicated Access zone are, or how to become one.
- The page gives no instance types for the Dedicated Access zones, including US-WEST-08A.
- The source is not rehosted. Its address is above.
