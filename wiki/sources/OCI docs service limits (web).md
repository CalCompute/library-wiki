---
title: OCI docs service limits (web)
type: source
created: 2026-12-14
updated: 2026-12-14
source_count: 1
tags: [A, oracle, oci, commercial-cloud, service-limits, gpu, vendor]
elements: [A]
origin: web
tier: corporate
citable: yes, attributed
url: https://docs.oracle.com/iaas/Content/General/service-limits/default.htm
rehost: no
---

# OCI docs service limits (web)

## Citation

Oracle. "Limits by Service." Oracle Cloud Infrastructure Documentation, Service Limits, page updated 2026-12-10. https://docs.oracle.com/iaas/Content/General/service-limits/default.htm. Fetched 2026-12-14; read 2026-12-14. Cached copy: `.cache/web/2026-12-14 OCI docs service limits (web).md`.

## Bottom line

- Oracle Cloud Infrastructure (OCI) lists the default limit of each service for four pricing models: Oracle Universal Credits, Pay As You Go, Trial and Always Free.
- For GPU instances, the Compute table gives "[Contact Us]" in place of a number. This holds for the V100 (GPU3), A100 (GPU4 and A100-v2) and A10 shapes, under Universal Credits and under Pay As You Go or Trial.
- For general-purpose CPU shapes, a Universal Credits tenancy has a limit of 2,000 OCPUs in some series. A Pay As You Go or Trial tenancy has 6 OCPUs.

## Background

Oracle sells the OCI cloud. A tenancy is a customer account. The page tells a reader which limits are open to a customer under each payment model. It says that the Console's "Limits, Quotas and Usage" page shows the limits that a tenancy has now. The page is vendor documentation.

## Key claims

- "The limits by service listings on this page show what type of limits you can get access to, based on the payment model you sign up with in OCI." (Limits by Service)
- "Total GPUs for instances that are created using shapes in the BM.GPU4 series | gpu4-count | [Contact Us] | [Contact Us]" (Compute Limits, Universal Credits and Pay As You Go or Trial columns).
- "Total GPUs for instances that are created using shapes in the BM.GPU.A100 series | gpu-a100-v2-count | [Contact Us] | [Contact Us]" (Compute Limits).
- "Total OCPUs (cores) for instances that are created using shapes in the VM.Standard2 and BM.Standard2 series | standard2-core-count | 2,000 | 6" (Compute Limits, Universal Credits and Pay As You Go or Trial).
- "Some of these limits can appear as Dynamic in the Console's Limits, Quotas and Usage page." (Limits by Service)
- Block Volume: 100 TB of aggregate size under Universal Credits, 30 TB under Pay As You Go and 200 GB under Trial (Block Volume Limits).

## Evidence and method

A vendor documentation page of about 95,000 characters in its Markdown copy. It has one table for each service. The Compute section lists the GPU shapes.

## Limits

- The page gives no GPU count. A customer asks Oracle for a GPU limit.
- It does not say which regions have GPU capacity. [OCI docs regions and availability domains (web)](OCI%20docs%20regions%20and%20availability%20domains%20%28web%29.md) lists the regions.
- Many limits depend on region, and the page gives them only for some series.
- The page lists no H100 or B200 shapes in its limit names.
- The source is not rehosted. Its address is above.
