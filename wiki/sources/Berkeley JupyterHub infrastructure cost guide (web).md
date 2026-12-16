---
title: Berkeley JupyterHub infrastructure cost guide (web)
type: source
created: 2026-12-15
updated: 2026-12-15
source_count: 1
tags: [A, B, jupyterhub, cloud-computing, education, cost-estimates, kubernetes, uc-berkeley]
elements: [A, B]
origin: web
tier: institutional
citable: yes
url: https://cdss.berkeley.edu/choosing-right-jupyterhub-infrastructure
rehost: no
---

# Berkeley JupyterHub infrastructure cost guide (web)

## Citation

UC Berkeley, Division of Computing, Data Science, and Society (CDSS). "Choosing the Right JupyterHub Infrastructure." Web page, cdss.berkeley.edu, no date. https://cdss.berkeley.edu/choosing-right-jupyterhub-infrastructure. The download is not rehosted. Fetched 2026-12-15. Read 2026-12-15.

## Bottom line

- The page compares five ways to run Jupyter notebooks for classes. They are free hosted services, JupyterHub on Kubernetes, The Littlest JupyterHub, Visual Studio Online and local notebooks.
- It gives monthly cost estimates on Google Cloud, Azure, AWS and DigitalOcean for small, average and large classes.
- It recommends The Littlest JupyterHub for courses of 100 or fewer students and JupyterHub on Kubernetes for larger classes.

## Background

The page is a guide from UC Berkeley's data science program. It states that the program uses JupyterHub on cloud computing resources. It gives sizing formulas and cost tables for the two self-hosted options.

## Key claims

- "JupyterHub is an open source service that creates on-demand cloud-based Jupyter notebook servers." (Summary)
- "Autoscaling is a key feature of Kubernetes that is the primary cost saver here - a Kubernetes cluster scales down at night and during weekends, scaling up on demand." (JupyterHub for Kubernetes Cost Estimates)
- "Deploying a JupyterHub in the cloud typically works out to be easier, especially if you don’t have much access to technical resources." (Frequently Asked Questions)
- "For courses of 100 or less students, we recommend The Littlest JupyterHub, and for classes with sizes greater than 100, we recommend JupyterHub on Kubernetes." (Frequently Asked Questions)

## Evidence and method

A practitioner guide with formulas, a comparison table and price tables from cloud providers. The cost tables use provider list prices from when the authors wrote the guide.

## Limits

- The page has no date, so its prices may be out of date. It says to see linked resources for the latest information.
- The estimates cover virtual machines for classroom use. They do not cover GPU or research workloads.
- For another cost study of JupyterHub in the cloud, see [Openscapes JupyterHub cloud costs 2025-05-01 (web)](Openscapes%20JupyterHub%20cloud%20costs%202025-05-01%20%28web%29.md).
