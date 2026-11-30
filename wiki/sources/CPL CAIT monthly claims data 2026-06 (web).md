---
title: CPL CAIT monthly claims data 2026-06 (web)
type: source
created: 2026-11-29
updated: 2026-11-29
source_count: 1
tags: [E, labor-market, unemployment-insurance, ai-exposure, edd, data]
elements: [E]
origin: web
tier: institutional
citable: yes
url: https://capolicylab.org/wp-content/uploads/2026/06/CAIT_monthly_claims_062026.xlsx
rehost: no
---

# CPL CAIT monthly claims data 2026-06 (web)

## Citation

California Policy Lab (CPL). "California AI Exposure and UI Claims Tracker - Monthly Update." Data file (.xlsx), date of data pull June 11, 2026. https://capolicylab.org/wp-content/uploads/2026/06/CAIT_monthly_claims_062026.xlsx. Cached copy: `.cache/web/2026-11-29 CPL CAIT monthly claims data 2026-06.md` (original: `.xlsx` beside it). Fetched 2026-11-29. Read 2026-11-29.

## Bottom line

- The file is the data behind the California AI-Unemployment Tracker (CAIT). It gives monthly counts of initial unemployment insurance (UI) claims in California from January 2017 to May 2026.
- It splits the counts by the AI exposure of the claimant's last job, with two measures. It also splits them by education, industry, age, gender, region and race or ethnicity.

## Background

CPL is a research center at the University of California. It built the tracker with the Employment Development Department (EDD). The tracker's home page is [California Policy Lab AI-Unemployment Tracker (web)](California%20Policy%20Lab%20AI-Unemployment%20Tracker%20%28web%29.md). The file has a README tab, a codebook tab and 14 data tabs. The method is in [CPL Tracking AI-Related Job Loss technical appendix (web)](CPL%20Tracking%20AI-Related%20Job%20Loss%20technical%20appendix%20%28web%29.md).

## Key claims

- "Monthly counts of initial California UI claims, broken out by an AI-exposure measure (and its quartile) and by demographic group." (README, What this file contains)
- "This file backs the public CAIT dashboard; figures shown in the dashboard but not stored here (additional percentages, ratios, or indexes) are calculated downstream from these columns." (README, What this file contains)
- "Anthropic = cl\_share (Claude task-coverage share); Eloundou = pop\_wavg\_msml\_beta (employment-weighted AI-exposure beta)." (codebook, measure)
- "In accordance with California UI program confidentiality requirements, data for cells with very few claims are suppressed." (README, Suppression)
- "Subsequent monthly updates of this tracker may revise counts for previously reported months as late and amended claims are processed." (README, Revisions)
- For May 2026, the Anthropic measure gives 65,457 claims in the "Top 25%" group, a share of 0.406714 of all claims. The Eloundou measure gives 50,641 claims in the "Top 25%" group, a share of 0.314656. (monthly\_claims tab)

## Evidence and method

This is an administrative data file. The data come from EDD UI records. Claimants report their occupation when they apply. The tracker gives each claimant an AI exposure score from that occupation. The tabs give claim counts, shares within a group, and mean AI exposure scores.

## Limits

- The file gives counts and scores only. It gives no analysis or findings. The findings are on the tracker page and in [CPL Tracking AI-Related Job Loss Using UI Claims Data (web)](CPL%20Tracking%20AI-Related%20Job%20Loss%20Using%20UI%20Claims%20Data%20%28web%29.md).
- Cells with few claims are suppressed, so some rows are missing.
- Later updates can change the counts for past months.
- The region tabs use California workforce planning regions, not the 13 Jobs First regions.
- This page reports only the README, the codebook and a few rows. The file has more than 50,000 data rows.
