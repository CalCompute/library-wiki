---
title: OCI docs regions and availability domains (web)
type: source
created: 2026-12-14
updated: 2026-12-14
source_count: 1
tags: [A, oracle, oci, commercial-cloud, regions, california, vendor]
elements: [A]
origin: web
tier: corporate
citable: yes, attributed
url: https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm
rehost: no
---

# OCI docs regions and availability domains (web)

## Citation

Oracle. "Regions and Availability Domains." Oracle Cloud Infrastructure Documentation, Infrastructure Services, Service Essentials, page updated 2026-06-22. https://docs.oracle.com/en-us/iaas/Content/General/Concepts/regions.htm. Fetched 2026-12-14; read 2026-12-14. Cached copy: `.cache/web/2026-12-14 OCI docs regions and availability domains (web).md`.

## Bottom line

- Oracle Cloud Infrastructure (OCI) lists 45 regions in its commercial realms, with the region name, identifier, location, key, realm key and number of availability domains.
- One region is in California: US West (San Jose), `us-sanjose-1`, key SJC, with one availability domain. US West (Phoenix) has three.
- A tenancy exists in one realm and cannot use regions of another realm. OCI also has government and dedicated realms, which this page does not list.

## Background

Oracle sells the OCI cloud. A region is "a localized geographic area". An availability domain is "one or more data centers located within a region". The page also explains fault domains, the limit on subscribed regions, and which resources are regional.

## Key claims

- "A region is a localized geographic area, and an availability domain is one or more data centers located within a region." (About Regions and Availability Domains)
- "Regions are grouped into realms. Your tenancy exists in a single realm and can access all regions that belong to that realm." (About Regions and Availability Domains)
- "US West (San Jose) | us-sanjose-1 | San Jose, CA | SJC | OC1 | 1" (commercial realms table)
- "US West (Phoenix) | us-phoenix-1 | Phoenix, AZ | PHX | OC1 | 3" (commercial realms table)
- "Trial, free tier, and pay-as-you-go tenancies are limited to one subscribed region." (Subscribed Region Limits)
- "Universal monthly credit tenancies can subscribe to all publicly released commercial regions." (Subscribed Region Limits)

## Evidence and method

A vendor documentation page. The count of 45 regions comes from the rows of its table. The page does not say which services or GPU shapes each region offers. For that it points to a "Service Availability" page.

## Limits

- The page lists the commercial realms only. It links to separate pages for the Oracle government cloud realms.
- It gives no GPU or capacity data. [OCI docs service limits (web)](OCI%20docs%20service%20limits%20%28web%29.md) gives the limits.
- The source is not rehosted. Its address is above.
