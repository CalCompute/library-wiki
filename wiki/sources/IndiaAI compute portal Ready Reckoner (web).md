---
title: IndiaAI compute portal Ready Reckoner (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, B, D, india, indiaai, meity, gpu-pricing, national-compute, international]
elements: [A, B, D]
origin: web
tier: primary
citable: yes
url: https://compute.indiaai.gov.in/files/Ready-Reckoner.pdf
rehost: no
---

# IndiaAI compute portal Ready Reckoner (web)

## Citation

IndiaAI Independent Business Division (IBD), Ministry of Electronics and Information Technology (MeitY), Government of India. "Ready Reckoner for Compute Users." Six-page PDF on the IndiaAI Compute Portal, PDF creation date 2026-03-13, prices "as per 13th March 2026" (one table "27th Feb' 2026"). https://compute.indiaai.gov.in/files/Ready-Reckoner.pdf. Cached copy: `.cache/web/2026-12-19 IndiaAI compute portal Ready Reckoner.md`. Fetched 2026-12-19. Read 2026-12-19.

## Bottom line

- The document matches AI use cases to GPU instance types that the IndiaAI Compute Portal offers. It gives an on-demand price in Indian rupees for each hour of each instance.
- It covers NVIDIA A100, H100, H200, B200, L4 and L40S, AMD MI300X and MI325X, and Intel Gaudi2 and Gaudi3.
- It calls its guidance "illustrative and non-exhaustive".

## Background

The portal is the application route for the compute part of the IndiaAI Mission. [IndiaAI compute portal home and FAQ (web)](IndiaAI%20compute%20portal%20home%20and%20FAQ%20%28web%29.md) describes the portal. [IndiaAI compute portal end user policy (web)](IndiaAI%20compute%20portal%20end%20user%20policy%20%28web%29.md) gives the rules for users. This document helps a user choose an instance before a request. The portal's rate list is the price basis for the user's bill of materials.

## Key claims

- "This document provides indicative guidance to assist users in mapping AI use-cases to appropriate GPU configurations available through the IndiaAI Compute Portal." (intro)
- "The guidance is illustrative and non-exhaustive and is intended solely to support informed decision-making." (intro)
- "Users are advised to undertake their own due diligence and technical assessment while determining their compute and GPU requirements, prior to submitting requests on the Compute Portal." (intro)
- "GenAI Production: 70B LLM Inferencing." (NVIDIA A100 Usage Guide, A100 80GB (8X))
- "Foundation Model Training: 70B-100B." (NVIDIA H100 & H100 NVL Usage Guide, H100 SXM (8X))
- "Long Context: 128k token processing." (NVIDIA H200 Usage Guide, H200 SXM (2X))

## Evidence and method

The document is an official reference table. Each guide has three columns: instance configuration, primary use cases and an on-demand price per hour. The PDF text prints the prices in the same row as the instance. Examples, read from the layout of the PDF:

- A100 80GB (1X): ₹135.9. A100 80GB (8X): ₹1087.2.
- H100 NVL (4X): ₹674.96. H100 SXM (8X): ₹1224.0.
- H200 SXM (1X): ₹140.0. H200 SXM (8X): ₹1125.0.
- B200 SXM (1X): ₹323.0. B200 SXM 8X: ₹2584.0.
- MI300X.1X: ₹168.22. MI325X.1X: ₹169.2. Gaudi3.1x: ₹153.0.

## Limits

- The document gives prices at one date, 13 March 2026 (27 February 2026 for the MI325X table). It does not say whether a price includes the subsidy that the end user policy describes.
- It does not give the exchange rate, the provider of each instance or the supply of each instance.
- The tables print some cells out of order in the Markdown copy. Read the PDF layout for a price and its instance.
- Prices are not comparable across rows without the instance size: the same GPU model appears in 1, 2, 4 and 8 card sizes.
