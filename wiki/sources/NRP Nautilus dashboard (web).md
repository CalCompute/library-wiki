---
title: NRP Nautilus dashboard (web)
type: source
created: 2026-12-07
updated: 2026-12-07
source_count: 1
tags: [A, nrp, nautilus, nsf, gpu, usage-metrics, dashboard]
elements: [A]
origin: web
tier: institutional
citable: yes
url: https://dash.nrp-nautilus.io/
rehost: no
---

# NRP Nautilus dashboard (web)

## Citation

National Research Platform (NRP). "National Research Platform" dashboard for the Nautilus cluster. Live web page, no date. https://dash.nrp-nautilus.io/. Cached copy: `.cache/web/2026-12-07 NRP Nautilus dashboard.md`. Fetched 2026-12-07. Read 2026-12-07.

## Bottom line

- The NRP dashboard shows live counts for Nautilus, the Kubernetes cluster of the NRP. On Dec. 7, 2026, it showed 129 sites, 513 nodes, 1.4K GPUs and 33.4K CPU cores.
- It also showed 31 nodes that serve the Open Science Data Federation (OSDF) cache.
- Its usage counters (GPUs allocated, Jupyter pods, research groups) failed to load on that day, with an error.

## Background

The NRP publishes this dashboard with a map of the sites that host its nodes. The page describes the NRP as a partnership of more than 50 institutions. It names the three lead institutions and the National Science Foundation (NSF) awards that support the work. Other pages in this library describe the NRP ([NRP about (web)](NRP%20about%20%28web%29.md); [NRP Policies (web)](NRP%20Policies%20%28web%29.md)).

## Key claims

- "Sites" "129" "Hosting NRP nodes"; "Nodes" "513" "Registered in Kubernetes". (counters)
- "GPUs" "1.4K" "Across all nodes"; "CPU Cores" "33.4K" "Across all nodes". (counters)
- "OSDF NODES" "31" "Nodes serving OSDF cache". (counters)
- "A partnership of more than 50 institutions, led by researchers at UC San Diego, University of Nebraska–Lincoln, and Massachusetts Green High Performance Computing Center." (footer of the map)
- "GPUs Allocated", "Running Jupyter Pods" and "Active Research Groups using GPUs" each show "Request failed with status 500". (usage counters)
- "This work was supported in part by National Science Foundation (NSF) awards CNS-1730158, ACI-1540112, ACI-1541349, OAC-1826967, OAC-2112167, CNS-2100237, CNS-2120019." (footer)

## Evidence and method

A live dashboard. The counters come from the cluster's own systems at the time of the fetch. The page rounds GPUs and CPU cores to the nearest hundred. It gives no method and no date for its counts.

## Limits

- The counters change over time. The figures above are those of the fetch on Dec. 7, 2026 only.
- A "Prometheus error" banner and failed usage counters show that part of the data did not load. The page gives no figure for use.
- The GPU count does not say which GPU models, or how many GPUs any user can get.
- The page says "more than 50 institutions". The NRP about page says "more than 70 institutions" and "70+ Locations" ([NRP about (web)](NRP%20about%20%28web%29.md)). The two pages may count different things.
- The source is not rehosted. Its address is above.
