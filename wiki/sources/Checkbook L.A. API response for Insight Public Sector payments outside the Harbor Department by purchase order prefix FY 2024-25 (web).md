---
title: Checkbook L.A. API response for Insight Public Sector payments outside the Harbor Department by purchase order prefix FY 2024-25 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [B, dataset, vendor-payments, city-of-los-angeles, insight-public-sector]
elements: [B]
origin: web
tier: primary
citable: yes, attributed
url: https://controllerdata.lacity.org/resource/pggv-e4fn.json?$select=substring(po_num,1,3)%20as%20po_prefix,department_name,count(*)%20as%20lines,sum(dollar_amount)%20as%20amount&$where=fiscal_year%3D'2025'%20AND%20upper(vendor_name)%20like%20'INSIGHT%20PUBLIC%25'%20AND%20department_name%20!%3D%20'HARBOR'&$group=po_prefix,department_name&$order=po_prefix,department_name&$limit=500
rehost: no
---

# Checkbook L.A. API response for Insight Public Sector payments outside the Harbor Department by purchase order prefix FY 2024-25 (web)

## Citation

City of Los Angeles, Office of the Controller. "Checkbook L.A. API response for Insight Public Sector payments outside the Harbor Department by purchase order prefix FY 2024-25." JSON array returned by the open data portal at controllerdata.lacity.org, dataset `pggv-e4fn`, for `fiscal_year` '2025'. Fetched 2026-12-24. https://controllerdata.lacity.org/resource/pggv-e4fn.json?$select=substring(po_num,1,3)%20as%20po_prefix,department_name,count(*)%20as%20lines,sum(dollar_amount)%20as%20amount&$where=fiscal_year%3D'2025'%20AND%20upper(vendor_name)%20like%20'INSIGHT%20PUBLIC%25'%20AND%20department_name%20!%3D%20'HARBOR'&$group=po_prefix,department_name&$order=po_prefix,department_name&$limit=500. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Checkbook L.A. API response for Insight Public Sector payments outside the Harbor Department by purchase order prefix FY 2024-25.json`.

## Bottom line

- The response has 56 grouped rows. They sum to $54,628,677.43 over 3,083 payment lines. All rows are payments to vendors whose name starts with INSIGHT PUBLIC, and none is a payment of the Harbor Department.
- Rows with the purchase order prefix CPO hold 3,007 lines and $53,212,536.61 (97.4% of the sum). The prefix GAE (Library) holds 59 lines and $1,379,482.45.
- The largest row is the Police Department: 325 lines, $12,829,298.74. The Information Technology Agency follows with 382 lines, $11,380,434.62.

## Background

The file is the answer to one query on the City's open data portal, not a published report. The query keeps payment lines of fiscal year 2025 whose vendor name starts with INSIGHT PUBLIC and whose department is not HARBOR. It takes the first three characters of the purchase order number (`po_num`) as `po_prefix`. It counts lines and sums `dollar_amount` for each group of prefix and department, with a limit of 500 rows. The response has 56 rows, so the limit did not cut it.

## Key claims

The quotes are cell values from the file. Sums are the sum of the `amount` values.

- Largest row: `"po_prefix":"CPO","department_name":"POLICE","lines":"325","amount":"12829298.74"`.
- Second row by amount: `"po_prefix":"CPO","department_name":"INFORMATION TECHNOLOGY AGENCY","lines":"382","amount":"11380434.62"`. The third is `"department_name":"BUILDING AND SAFETY","lines":"165","amount":"4645579.99"`.
- The Library row has the prefix GAE: `"po_prefix":"GAE","department_name":"LIBRARY","lines":"59","amount":"1379482.45"`.
- One row has the prefix SC3: `"po_prefix":"SC3","department_name":"INFORMATION TECHNOLOGY AGENCY","lines":"1","amount":"217950"`.
- Prefix BPO: 6 rows, 13 lines, $3,874.96. Prefix CPO: 45 rows, 3,007 lines, $53,212,536.61.
- Three rows have no `po_prefix`. Each has one line and a negative amount: `"department_name":"MAYOR","lines":"1","amount":"-182982.67"`, `"department_name":"PUBLIC WORKS - ENGINEERING","lines":"1","amount":"-1894.64"` and `"department_name":"ZOO","lines":"1","amount":"-289.28"`. They sum to $-185,166.59.

## Evidence and method

- A city payment ledger, grouped by purchase order prefix and department. The response has no payment date, no description and no purchase order number.
- The sum agrees with [Checkbook L.A. API response for authority numbers of five payees FY 2024-25 (web)](Checkbook%20L.A.%20API%20response%20for%20authority%20numbers%20of%20five%20payees%20FY%202024-25%20%28web%29.md): its Insight rows outside the Harbor Department also sum to $54,628,677.43 over 3,083 lines. The department sums agree between the two files for the Information Technology Agency, Mayor, Public Works - Engineering, Zoo and Library. To compare, add this file's CPO, SC3, GAE and no-prefix rows.

## Limits

- The prefix is the first three characters of a purchase order number. The response does not say what BPO, CPO, GAE or SC3 mean.
- The response gives no item description, so it does not show what the City bought from the vendor. It names no cloud service, GPU or AI product.
- It leaves out the Harbor Department. The Harbor rows of the same vendor are in the authority-number response.
- Three rows have a negative amount and no prefix. The response does not say whether they are credits or corrections.
