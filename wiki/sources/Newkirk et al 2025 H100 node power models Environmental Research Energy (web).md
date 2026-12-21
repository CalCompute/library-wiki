---
title: Newkirk et al 2025 H100 node power models Environmental Research Energy (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, B, energy, ai-training, h100, power-demand, data-centers, grid, lawrence-berkeley-national-laboratory]
elements: [A, B]
origin: web
tier: peer-reviewed
citable: yes
url: https://www.osti.gov/servlets/purl/3484620
rehost: yes
---

# Newkirk et al 2025 H100 node power models Environmental Research Energy (web)

## Citation

Alex C. Newkirk, Jared Fernandez, Jonathan Koomey, Imran Latif, Emma Strubell, Arman Shehabi and Constantine Samaras. "Empirically-calibrated H100 node power models for accurate AI training energy estimation." *Environmental Research: Energy* 2 (2025) 045016. IOP Publishing, published 2025-12-08. DOI 10.1088/2753-3751/ae2486. Open access, Creative Commons Attribution 4.0. Copy from the Office of Scientific and Technical Information (OSTI), https://www.osti.gov/servlets/purl/3484620. Read 2026-12-19. Original in `raw/web/2026-12-19 Newkirk et al 2025 H100 node power models Environmental Research Energy.pdf`.

## Bottom line

- The paper measures the power that 8-GPU NVIDIA H100 servers draw during AI training. The measured draw stays at or below 76% of the 10.2 kW manufacturer rating.
- The authors build a model that predicts node power from floating-point operations (FLOPs). It predicts energy use with a lower error than models that use the rated power.
- Transformer training shows large swings in power draw. Convolutional network training shows a flat draw.
- A worked example gives 49.0 gigawatt-hours (GWh) for a 20,000-GPU cluster over 90 days, against 68 GWh at the rated power.

## Background

Most estimates of AI training energy multiply GPU-hours by the chip's rated maximum power, known as thermal design power (TDP). The authors state that real node-level measurements are scarce. Their measurements come from Brookhaven National Laboratory (BNL).

The authors work at Lawrence Berkeley National Laboratory, Carnegie Mellon University, Koomey Analytics and Brookhaven National Laboratory. The eScholarship record of the University of California lists the paper as peer reviewed.

## Key claims

- "Our analysis focuses specifically on IT electricity use for several reasons." (Section 1.1, Background and motivation)
- "we find that actual power draw consistently remains well below thermal design TDP, with even computationally intensive workloads drawing on average no more than 76% of TDP." (Section 2, Estimating AI electricity use)
- "Note that the average and maximum power draw measured in each workload never approached the manufacturer rated maximum of 10.2 kW." (Section 5.1, Workload characterization)
- "Our architecture fixed-effect asymptotic model predicts each node draws 7.3 kW." (Section 8, Discussion)
- "we estimate this cluster would consume approximately 49.0 GWh of electricity." (Section 8, Discussion)
- "Facility data is necessary to confirm generalization of these results or to characterize distinct behaviors at larger cluster scale." (Section 7, Limitations)
- "Reliable documentation of node-level hardware performance for current generation workloads and servers is scarce" (Section 2, Estimating AI electricity use)

## Evidence and method

The dataset joins two sources. The first is time-series power data from one 8-GPU H100 DGX node at BNL, sampled every 5 minutes. The second is open MLPerf Training v4.0 power submissions from SustainableMetalCloud, sampled about every 2 seconds, with 1 to 64 nodes. The workloads are ResNet image classification, GPT-3 175B and Llama.

The authors fit a weighted regression with clustered standard errors. They compare three model forms: asymptotic, architecture-specific and sigmoid. The text reports an out-of-sample error of 5.39% for the architecture-specific model.

The discussion section works an example. The cluster is hypothetical, in Iowa, with 20,000 H100 GPUs in 2,500 nodes. It trains for 90 days with a power usage effectiveness (PUE) of 1.1. Using the rated 10.2 kW per node gives 68 GWh, 19 GWh more than the model.

## Limits

- The page covers the abstract, sections 1 to 8 and 10. It does not cover the appendices on hardware, inference and fan power.
- The data come from H100 nodes with 8 GPUs. The authors state that newer chips and rack-scale pods may behave differently.
- The authors do not measure cooling or facility power. They state that they need facility data to confirm the results for large clusters.
- The reported error figures differ inside the paper. The model error is 11.4% in the abstract, 11.5% in the introduction and 11.05% in the Figure 4 caption. The error of the rated-power approach is 27% to 37% in the abstract and 21.82% for chips and 42.41% for nodes in the caption.
- The paper does not study California facilities or costs.
- The Markdown copy of the abstract has missing spaces from the PDF text layer. The original is the authority.
