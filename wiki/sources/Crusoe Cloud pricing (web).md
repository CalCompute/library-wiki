---
title: Crusoe Cloud pricing (web)
type: source
created: 2026-12-22
updated: 2026-12-22
source_count: 1
tags: [A, B, crusoe, commercial-cloud, pricing, gpu, inference, vendor]
elements: [A, B]
origin: web
tier: corporate
citable: yes, attributed
url: https://www.crusoe.ai/cloud/pricing
rehost: no
---

# Crusoe Cloud pricing (web)

## Citation

Crusoe. "Crusoe Cloud pricing." Crusoe website, no date. https://www.crusoe.ai/cloud/pricing. Fetched 2026-12-22; read 2026-12-22. Cached copy: `.cache/web/2026-12-22 Crusoe Cloud pricing.md`.

## Bottom line

- Crusoe lists on-demand prices per GPU hour. Read in table order: B300 $9.90, B200 $8.50, H200 $5.40, H100 $4.50, A100 SXM $2.30, A100 PCIe $2.00, L40S $1.50 and AMD MI300X $3.45.
- Newer GPUs (Vera Rubin, GB300, GB200, AMD MI355X) show "Contact sales".
- Self-serve model deployments run from $6.30 an hour (H100) to $10.20 an hour (B200).
- Crusoe charges for no network ingress or egress, inside a VPC or to the public internet.

## Background

Crusoe sells GPU cloud, managed inference and serverless fine-tuning. The page has one price section for each. The fetched table text loses the row labels. The GPU prices above follow the order of the GPU models on the page.

## Key claims

- "Avoid GPU lock-ins with tailored agreements that scale with your needs and budget." (Built for value, scalability & speed)
- "Do you charge for data transfer?" (FAQ question)
- "At this time, Crusoe Cloud does not charge for network ingress or egress, either within a VPC or to/from the public internet." (FAQ answer)
- "On-demand pricing is our most flexible option, billed per-hour (or per-second) with no minimum commitment" (FAQ)

## Evidence and method

A vendor price list. Its sections cover GPU instances, CPU instances ($0.04 per vCPU hour for general purpose), storage and Kubernetes ($0.10 per cluster hour). Persistent disks cost $0.08 per GiB month. It also prices serverless fine-tuning and managed inference per million tokens.

## Limits

- A price page shows list prices on the fetch date. It does not show what a customer pays after a contract, a discount or a credit.
- Spot and reserved prices are not shown. The page says to contact sales.
- The mapping of GPU rows to prices rests on page order. Check the live page before a report uses one price.
