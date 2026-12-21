---
title: Google Cloud GPU regions and zones page (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, google-cloud, compute-engine, gpu, regions-zones, ai-zones, us-west2, vendor]
elements: [A]
origin: web
tier: corporate
citable: no
url: https://docs.cloud.google.com/compute/docs/regions-zones/gpu-regions-zones
rehost: no
---

# Google Cloud GPU regions and zones page (web)

## Citation

Google Cloud. "GPU locations," Compute Engine documentation. Web page, docs.cloud.google.com, undated. https://docs.cloud.google.com/compute/docs/regions-zones/gpu-regions-zones

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 Google Cloud GPU regions and zones page.html` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- The page lists, by region and zone, which GPU models Google Cloud offers on Compute Engine, Google Kubernetes Engine and AI Hypercomputer.
- In California, the page lists zones us-west2-b and us-west2-c in Los Angeles. Zone us-west2-b has N1 T4 and P4 GPUs. Zone us-west2-c adds the A4 series.
- Google also runs "AI zones" for large AI workloads. A project needs pre-reserved capacity to use one.

## Background

Google Cloud is a commercial cloud provider. This documentation page serves customers who plan where to deploy GPU workloads. It links to the GPU machine types page.

## Key claims

- "The availability of specific GPU models varies by region and zone." (Introduction)
- "to use an AI zone, you must have pre-reserved capacity allocated." (Zones that support GPUs, AI zones)
- "Contact your Google Cloud account team to secure capacity in an AI zone." (Zones that support GPUs, AI zones)
- "NVIDIA T4 and P4 GPUs reach end of support on August 1, 2027." (GPU availability, caution)

## Evidence and method

- A vendor documentation page of about 8,600 words, built around a table of zones. This page draws on the introduction, the AI zones note and the table rows for the western United States.
- The Oregon zones us-west1-a, -b and -c list more GPU series, including A3 Mega, A3 High, A3 Ultra and A5X. Salt Lake City and Las Vegas zones list A3, A4, A2, G2 and G4 series.
- All other rows and the feature availability table were not read in detail.

## Limits

- The table is a list of availability, not of capacity or quota.
- The page has no date. Zone lists change over time.
- It gives no price and does not state who may reserve capacity.
