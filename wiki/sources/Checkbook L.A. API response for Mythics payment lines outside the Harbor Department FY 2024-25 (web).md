---
title: Checkbook L.A. API response for Mythics payment lines outside the Harbor Department FY 2024-25 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [B, dataset, vendor-payments, city-of-los-angeles, oracle, mythics]
elements: [B]
origin: web
tier: primary
citable: yes, attributed
url: https://controllerdata.lacity.org/resource/pggv-e4fn.json?$select=department_name,description,detailed_item_description,po_num,count(*)%20as%20lines,sum(dollar_amount)%20as%20amount&$where=fiscal_year%3D'2025'%20AND%20upper(vendor_name)%20like%20'MYTHICS%25'%20AND%20department_name%20!%3D%20'HARBOR'&$group=department_name,description,detailed_item_description,po_num&$order=department_name,po_num&$limit=500
rehost: no
---

# Checkbook L.A. API response for Mythics payment lines outside the Harbor Department FY 2024-25 (web)

## Citation

City of Los Angeles, Office of the Controller. "Checkbook L.A. API response for Mythics payment lines outside the Harbor Department FY 2024-25." JSON array returned by the open data portal at controllerdata.lacity.org, dataset `pggv-e4fn`, for `fiscal_year` '2025'. Fetched 2026-12-24. https://controllerdata.lacity.org/resource/pggv-e4fn.json?$select=department_name,description,detailed_item_description,po_num,count(*)%20as%20lines,sum(dollar_amount)%20as%20amount&$where=fiscal_year%3D'2025'%20AND%20upper(vendor_name)%20like%20'MYTHICS%25'%20AND%20department_name%20!%3D%20'HARBOR'&$group=department_name,description,detailed_item_description,po_num&$order=department_name,po_num&$limit=500. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Checkbook L.A. API response for Mythics payment lines outside the Harbor Department FY 2024-25.json`.

## Bottom line

- The response has 35 grouped rows. They sum to $253,185.72 over 43 payment lines, in 5 departments. All are payments to vendors whose name starts with MYTHICS, outside the Harbor Department.
- Building and Safety holds 27 lines and $143,805.72 (56.8%), all under purchase order CPO08250000457364. The line items are Oracle database and middleware products, such as "ORACLE DATABASE ENTERPRISE EDITION" and "ORACLE WEBLOGIC SUITE".
- Five rows of the non-departmental special purpose fund sum to $103,383.89. Their descriptions are "ANNUAL ORACLE SUPPORT RENEWAL" with a date range.

## Background

The file is the answer to one query on the City's open data portal, not a published report. The query keeps payment lines of fiscal year 2025 whose vendor name starts with MYTHICS and whose department is not HARBOR. It counts lines and sums `dollar_amount` for each group of department, description, item description and purchase order number, with a limit of 500 rows. The response has 35 rows, so the limit did not cut it.

## Key claims

The quotes are cell values from the file. Sums are the sum of the `amount` values.

- Largest row: `"detailed_item_description":"ORACLE WEBCENTER SUITE PLUS - PROCESSOR PERPETUAL - COVERAGE","po_num":"CPO08250000457364","lines":"1","amount":"27484.5"`. The item descriptions in the file end at 60 characters or fewer, and some stop in the middle of a word.
- Second row: `"detailed_item_description":"ORACLE DATABASE ENTERPRISE EDITION - PROCESSOR PERPETUAL - C","po_num":"CPO08250000457364","lines":"1","amount":"26842.97"`.
- Fire: `"description":"ORACLE SOFTWARE SUPPORT RENEWAL FY 25-26"`, two lines, $2,410.68, purchase order CPO38250000461278.
- General Services: `"description":"ORACLE LICENSE-DATABASE-TECHN. SUPPORT# 2053314"`, one line, $2,966.28.
- Non-departmental: `"description":"ANNUAL ORACLE SUPPORT RENEWAL (3/2/25 - 3/1/26)"`, four rows from $13,783.35 to $26,473.13, and one row `"description":"ANNUAL ORACLE SUPPORT RENEWAL (12/1/24 - 5/31/25)"` for $25,992.74.
- Public Works - Street Services: `"detailed_item_description":"PRIMAVERA P6 ENTERPRISE PROJECT"`, one line, $619.15.
- Departments, in order: Building And Safety 27 lines, $143,805.72; Fire 2 lines, $2,410.68; General Services 1 lines, $2,966.28; Non-Departmental - Appropriations To Special Purpose Fund 12 lines, $103,383.89; Public Works - Street Services 1 lines, $619.15.

## Evidence and method

- A city payment ledger, grouped by department, description, item description and purchase order. It is the item-level view of the Mythics rows outside the Harbor Department.
- The sum agrees with [Checkbook L.A. API response for authority numbers of five payees FY 2024-25 (web)](Checkbook%20L.A.%20API%20response%20for%20authority%20numbers%20of%20five%20payees%20FY%202024-25%20%28web%29.md): its Mythics rows outside the Harbor Department sum to $253,185.72 over 43 lines, by the same departments.

## Limits

- The lines are Oracle licence, support and software items that a reseller sold. They are not cloud capacity, GPU time or an AI service.
- The response has no payment date, so it does not show when each line was paid. The item descriptions stop at about 60 characters, and the coverage dates of the Building and Safety items are not readable.
- The response leaves out the Harbor Department. The Harbor rows of the same vendor are in the authority-number response.
- One row, Public Works - Street Services, has no `description` field.
