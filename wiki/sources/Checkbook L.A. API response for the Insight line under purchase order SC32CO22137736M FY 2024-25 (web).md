---
title: Checkbook L.A. API response for the Insight line under purchase order SC32CO22137736M FY 2024-25 (web)
type: source
created: 2026-12-25
updated: 2026-12-25
source_count: 1
tags: [B, dataset, vendor-payments, city-of-los-angeles, insight]
elements: [B]
origin: web
tier: primary
citable: yes, attributed
url: https://controllerdata.lacity.org/resource/pggv-e4fn.json?$select=transaction_date,department_name,account_name,detailed_item_description,po_num,dollar_amount&$where=fiscal_year%3D'2025'%20AND%20po_num%3D'SC32CO22137736M'
rehost: no
---

# Checkbook L.A. API response for the Insight line under purchase order SC32CO22137736M FY 2024-25 (web)

## Citation

City of Los Angeles, Office of the Controller. "Checkbook L.A. API response for the Insight line under purchase order SC32CO22137736M FY 2024-25." JSON array returned by the open data portal at controllerdata.lacity.org, dataset `pggv-e4fn`, for `fiscal_year` '2025'. Fetched 2026-12-24. https://controllerdata.lacity.org/resource/pggv-e4fn.json?$select=transaction_date,department_name,account_name,detailed_item_description,po_num,dollar_amount&$where=fiscal_year%3D'2025'%20AND%20po_num%3D'SC32CO22137736M'. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Checkbook L.A. API response for the Insight line under purchase order SC32CO22137736M FY 2024-25.json`.

## Bottom line

- The response has one payment line: $217,950 on 2025-03-18, from the Information Technology Agency, under purchase order SC32CO22137736M.
- The line description reads "FIBER OPTICS INFRASTRUCTURE IB-016-22". It names no cloud capacity, GPU or AI service.

## Background

The file is the answer to one query on the City's open data portal, not a published report. The query keeps the payment lines of fiscal year 2025 whose purchase order number is SC32CO22137736M. It returns six fields: `transaction_date`, `department_name`, `account_name`, `detailed_item_description`, `po_num` and `dollar_amount`. It does not return the vendor name. The consortium's research took the purchase order from the Insight Public Sector row of [Checkbook L.A. API response for Insight Public Sector payments outside the Harbor Department by purchase order prefix FY 2024-25 (web)](Checkbook%20L.A.%20API%20response%20for%20Insight%20Public%20Sector%20payments%20outside%20the%20Harbor%20Department%20by%20purchase%20order%20prefix%20FY%202024-25%20%28web%29.md): that page has one row with the prefix SC3: Information Technology Agency, 1 line, 217950.

## Key claims

The quotes are cell values from the file.

- Description: `"detailed_item_description":"FIBER OPTICS INFRASTRUCTURE IB-016-22. TO ENCUMBER $770,950.00"`.
- Line: `"transaction_date":"2025-03-18T00:00:00.000","department_name":"INFORMATION TECHNOLOGY AGENCY","account_name":"CONTRACTUAL SERVICES","po_num":"SC32CO22137736M","dollar_amount":"217950"`.

## Evidence and method

- A city payment ledger, one row for each payment line. The amount and department agree with the SC3 row of the Insight prefix page cited above.
- The description states that the purchase order encumbers $770,950.00. The line pays $217,950 of it.

## Limits

- The response does not name the vendor. The link to Insight comes from the query's origin, the SC3 row of the prefix page, and not from this file.
- It covers fiscal year 2025 only. It does not show payments under this purchase order in other years, so it does not show how much of the $770,950.00 was paid.
- "IB-016-22" is not defined in the file.
