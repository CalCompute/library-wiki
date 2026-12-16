---
title: Openscapes JupyterHub cloud costs 2025-05-01 (web)
type: source
created: 2026-12-15
updated: 2026-12-15
source_count: 1
tags: [B, D, jupyterhub, cloud-costs, nasa, noaa, cost-reporting, usage-monitoring]
elements: [B, D]
origin: web
tier: trade
citable: no
url: https://openscapes.org/blog/2025-05-01-community-call-hub-cloud-costs/
rehost: no
---

# Openscapes JupyterHub cloud costs 2025-05-01 (web)

## Citation

Teucher, Andy, Alex Lewandowski, Eli Holmes, Tasha Snow, Yuvi and Julie Lowndes. "What we’re learning about cloud costs for Earth science workflows in our JupyterHub." Openscapes blog, May 1, 2025. https://openscapes.org/blog/2025-05-01-community-call-hub-cloud-costs/. The download is not rehosted. Fetched 2026-12-15. Read 2026-12-15.

## Bottom line

- Openscapes and partners at NASA, NOAA and 2i2c report how they track and manage cloud costs on shared JupyterHubs. They gave the talk at a community call on April 22, 2025.
- One example workflow cost $0.74 when run on the NASA Openscapes Hub. It moved there from the Alaska Satellite Facility OpenSARLab hub.
- The speakers use open source tools, such as Prometheus and Grafana, to report usage and cost for each user and each workflow.

## Background

The post is a summary of a community call. Five speakers gave short talks on JupyterHubs. The post lists their topics, links to slides, notes and a recording, and links to the tools they use. The post is a blog, not a report.

## Key claims

- "An example workflow transported from Alaska Satellite Facility (ASF) OpenSARLab to NASA Openscapes Hub cost $0.74." (One punchline)
- "This cost does not reflect the cost of technical infrastructure & development, plus the training and upskilling the researcher needs." (One punchline)
- "Tracking usage and attributing costs to specific users and workflows can be tricky on these shared hubs, and we have been learning some strategies and tools to help us understand them." (introduction)
- "Data storage in the cloud can be very expensive, and incurs ongoing costs just sitting there." (Communicating usage and costs)
- "Challenges of “the right size”: overallocate and pay too much for what you need; or underallocate and run out of memory or compute." (A real science workflow)

## Evidence and method

A blog post that summarizes talks. The cost example is one workflow that ran on an AWS r5.xlarge instance at $0.252 an hour, with about 28 GB of data. The post gives no full cost tables. It points to monthly reports on openscapes.cloud.

## Limits

- The $0.74 figure is for one workflow. The post says that different hubs have different focuses and architectures, so costs differ.
- The call also showed the cost of an unused hub and the cost of a workshop. The post gives no figures for them. The slides and reports are not read for this page.
- The post does not cover California.
