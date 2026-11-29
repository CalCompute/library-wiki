---
title: Stanford Marlowe tech specs (web)
type: source
created: 2026-11-28
updated: 2026-11-28
source_count: 1
tags: [A, stanford, marlowe, campus-compute, hardware, gpu, h100, dgx-superpod, california]
elements: [A]
origin: web
tier: institutional
citable: yes
url: https://marlowe-research.stanford.edu/documentation/specs/
rehost: no
---

# Stanford Marlowe tech specs (web)

## Citation

Stanford Institute for Human-Centered Artificial Intelligence (Stanford HAI), Stanford University. "Marlowe Tech Specs." Marlowe documentation, date not stated. https://marlowe-research.stanford.edu/documentation/specs/. Fetched 2026-11-28. Read 2026-11-28. Cached copy: `.cache/web/2026-11-28 Stanford Marlowe tech specs.md`.

## Bottom line

- Marlowe is one Scalable Unit of an NVIDIA DGX H100 SuperPOD: 31 DGX H100 servers, each with 8 H100 GPUs of 80 GB.
- Its measured compute power is 11.1 PFlops on High Performance Linpack (HPL). It has 2.5 PB of Lustre scratch storage and 3 PB of IntelliFlash storage.

## Background

This is the hardware page of Marlowe, the GPU system at Stanford that Stanford HAI manages. It lists the server, network and storage parts. [Stanford Marlowe about (web)](Stanford%20Marlowe%20about%20%28web%29.md) gives who runs it and who can use it, and [Stanford Marlowe access and rates (web)](Stanford%20Marlowe%20access%20and%20rates%20%28web%29.md) gives its prices.

## Key claims

- "Marlowe consists of a 1SU (Scalable Unit) NVIDIA DGX H100 SuperPOD. One H100 Scalable Unit is 31 NVIDIA DGX H100 servers." (Introduction)
- "Compute power: 11.1 PFlops, measured with High Performance Linpack (HPL)." (Introduction)
- "Each DGX H100 has: 2 x Intel Xeon Platinum 8480C 8 x NVIDIA H100 80GB 2TB Memory 400G NICs for fast data access" (DGX H100 Specs)
- "100Gb Ethernet network to connect to the campus network (SUNet) and the outside world" (Networking)
- "2.5PB of DDN ExaScaler Lustre storage 3PB of DDN IntelliFlash storage" (Storage)

## Evidence and method

This is a short technical list from the system's operator. It gives one benchmark result and the hardware. It gives no use data.

## Limits

- The page gives no date, no price and no access rules.
- It does not give the total number of GPUs. With 31 servers of 8 GPUs, the total is 248, as the about page states.
