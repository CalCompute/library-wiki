---
title: UCSF RBVI AlphaFold 3 on CoreHPC (web)
type: source
created: 2026-12-11
updated: 2026-12-11
source_count: 1
tags: [A, D, ucsf, corehpc, alphafold, gpu, model-licence, life-sciences, campus-compute, california]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://www.rbvi.ucsf.edu/chimerax/data/corehpc_folding_sep2026/corehpc_af3.html
rehost: no
---

# UCSF RBVI AlphaFold 3 on CoreHPC (web)

## Citation

Goddard, Tom. "How to run AlphaFold 3 on the UCSF CoreHPC cluster." UC San Francisco (UCSF), Resource for Biocomputing, Visualization, and Informatics (RBVI), September 23, 2026. https://www.rbvi.ucsf.edu/chimerax/data/corehpc_folding_sep2026/corehpc_af3.html. Cached copy: `.cache/web/2026-12-11 UCSF RBVI AlphaFold 3 on CoreHPC.md`. Fetched 2026-12-11. Read 2026-12-11.

## Bottom line

- A how-to guide for AlphaFold 3 protein structure predictions on UCSF's CoreHPC cluster. Anyone with a CoreHPC account can use it.
- The AlphaFold 3 model parameters licence does not allow commercial use of predictions. For commercial work, CoreHPC runs OpenFold 3 or Boltz 2.
- The guide names three GPU types on CoreHPC and gives job settings, run times and memory limits.

## Background

RBVI is a UCSF unit, and the guide is on its website. The author wrote it for UCSF researchers who use CoreHPC. It shows job scripts for the SLURM queueing system, an input file, the output files and the commands used to install AlphaFold 3 version 3.0.4. It also describes two lower-memory versions of AlphaFold 3 that a researcher at the Gladstone Institute made.

## Key claims

- "Alphafold 3 is installed on the UCSF CoreHPC compute cluster for anyone with a CoreHPC account to run structure predictions. CoreHPC is the hardest slowest way to make predictions." (Introduction)
- "The Google AlphaFold 3 model parameters license does not allow commercial use of predictions. For commercial applications CoreHPC can run predictions with OpenFold 3 or Boltz 2." (Non-commercial use only)
- GPU types on CoreHPC: "Nvidia RTX Pro 6000 (96 GB)", "Nvidia H100 NVL (94 GB)" and "Nvidia L40S (48 GB)". (Running a prediction)
- "MSA compute time takes about 20 minutes per protein sequence, and inference time takes 1 minute to 1 hour (300 - 8000 residues)." (Running a prediction)
- A run on the GPU queue spends most of its time on the CPU. "This leaves the gpu idle and prevents others from running gpu jobs." The guide tells users to run the alignment step on a CPU node first. (MSA and templates on CPU)
- "AlphaFold 3 is not installed as a Docker or Apptainer image." (Commands used to install AlphaFold 3)

## Evidence and method

A user guide by one researcher, with example scripts and the author's run times. The memory figures for the low-memory versions come from the AlphaFold performance documentation and from "personal communication" with their author. The guide gives no test data for its accuracy claim.

## Limits

- The guide does not give the number of GPUs or nodes on CoreHPC, or the cost of an account.
- It does not say who can get a CoreHPC account.
- It does not describe the terms of the OpenFold 3 or Boltz 2 licences.
- The statement that the low-memory versions are "as accurate as the official AlphaFold 3.0.4" rests on a personal communication.
- The source is not rehosted. Its address is above.
