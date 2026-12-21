---
title: SDSC NRP system architecture (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, sdsc, nrp, a100, a10, fpga, gigaio, hardware]
elements: [A]
origin: web
tier: institutional
citable: yes
url: https://sdsc.edu/systems/nrp/system_architecture.html
rehost: no
---

# SDSC NRP system architecture (web)

## Citation

San Diego Supercomputer Center (SDSC), UC San Diego. "System Architecture," National Research Platform. SDSC Systems page, © 2026. https://sdsc.edu/systems/nrp/system_architecture.html

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 SDSC NRP system architecture.html` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- NRP has one high-performance subsystem at SDSC. It has two FP32-optimized subsystems, one at the University of Nebraska-Lincoln (UNL) and one at the Massachusetts Green High Performance Computing Center (MGHPCC).
- The SDSC subsystem lists 8 HGX A100 servers. Each has 8 NVIDIA A100 GPUs of 80 GB. It also lists 4 FPGA pooling appliances with 8 Alveo U55C FPGAs each, and a GigaIO low-latency fabric.
- The FP32 subsystems list 18 GPU servers with 8 NVIDIA A10 GPUs each.

## Background

SDSC publishes this hardware description of NRP. It has an overview paragraph and two configuration tables.

## Key claims

- "NRP is a heterogeneous, nationally distributed, open system that features CPUs, FP32- and FP64-optimized GPUs, and FPGAs" (National Research Platform (NRP))
- "| HGX A100 servers | 8 |" (NRP HPC Subsystem (located at SDSC))
- "| HBM2 Memory per GPU | 80 GB |" (NRP HPC Subsystem (located at SDSC))
- "| NVIDIA A10 GPUs/node | 8 |" (NRP FP32 Subsystem)
- "Each of the three sites (SDSC, UNL, and MGHPCC) includes ~1 PB of useable disk space." (National Research Platform (NRP))

## Evidence and method

- A system specification page. It gives host CPUs (AMD EPYC), memory, network adapters and storage for each subsystem.
- It says a content delivery network gives data access within about 10 ms round trip. It says a Bring Your Own Resource program lets campuses add hardware.

## Limits

> ⚠️ Contradiction: this page lists 8 HGX A100 servers at SDSC. [SDSC NRP user guide (web)](SDSC%20NRP%20user%20guide%20%28web%29.md) lists 1.

- The page gives no access rules and no rates.
- The table does not say whether the 18 A10 servers are the total or the number at each site.
- [NRP Nautilus dashboard (web)](NRP%20Nautilus%20dashboard%20%28web%29.md) shows far more GPUs for the whole Nautilus cluster. This page covers only the NSF-funded NRP hardware.
