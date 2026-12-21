---
title: NRP paper arXiv 2411.12038 (web)
type: source
created: 2026-12-17
updated: 2026-12-17
source_count: 1
tags: [A, nrp, nautilus, kubernetes, deep-learning, remote-sensing, gpu, preprint]
elements: [A]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2411.12038v1
rehost: no
---

# NRP paper arXiv 2411.12038 (web)

## Citation

J. Alex Hurt, Anes Ouadou, Mariam Alshehri and Grant J. Scott (University of Missouri-Columbia). "Scaling Deep Learning Research with Kubernetes on the NRP Nautilus HyperCluster." arXiv preprint 2411.12038v1 (arXiv stamp dated 18 Nov 2024). https://arxiv.org/pdf/2411.12038v1

The download is not rehosted. Cached copy: `.cache/web/2026-12-17 NRP paper arXiv 2411.12038.pdf` (Markdown copy beside it). Fetched 2026-12-17. Read 2026-12-17.

## Bottom line

- Researchers at the University of Missouri trained 234 deep neural models on the National Research Platform (NRP) Nautilus cluster, for 4,040 hours in total.
- The paper describes Nautilus as a Kubernetes cluster with over 1,300 NVIDIA GPUs and 19,000 CPU cores.
- The work covers three remote-sensing tasks: overhead object detection, burned-area segmentation and deforestation detection.

## Background

This is a preprint, not a peer-reviewed paper. A university team reports how it used Nautilus to automate and scale deep-learning training. Nautilus is the Kubernetes cluster behind the NRP.

## Key claims

- "models are trained on Nautilus, for a total time of 4,040 hours." (Abstract)
- "from as little as the NVIDIA GTX 1080 (11 GB) to as high as the NVIDIA A100 (80GB)." (III. Experiments, A. Overhead Object Detection with Transformers)
- "In total, over 4000 hours of compute are performed in parallel on Nautilus, the equivalent of over five and a half months" (III. Experiments, D. Scaling Overhead Vision with Nautilus)
- "Nautilus offers us a solution to this problem," (III. Results, burned area segmentation)

## Evidence and method

- An applied case study with tables of GPU-hours, memory and data volumes for each task. Training used four GPUs for each model, with automated Kubernetes jobs and data on persistent volumes.
- The paper reports 30 transformer and convolutional models trained in 2,142 wall-clock hours and 137 TB of imagery processed in that part.
- The Markdown copy of this PDF has missing spaces in many lines. I quote only lines with correct spacing.

## Limits

- The paper does not describe how a user gets access to Nautilus or what it costs.
- Its cluster figures are from late 2024. [NRP Nautilus dashboard (web)](NRP%20Nautilus%20dashboard%20%28web%29.md) shows larger counts in December 2026.
- It reports no California policy and no outside review of the results.
