---
title: Checkbook L.A. API response for payment lines of Carahsoft FY 2024-25 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [B, dataset, vendor-payments, city-of-los-angeles, carahsoft]
elements: [B]
origin: web
tier: primary
citable: yes, attributed
url: https://controllerdata.lacity.org/resource/pggv-e4fn.json?$select=transaction_date,department_name,account_name,description,po_num,dollar_amount&$where=fiscal_year%3D'2025'%20AND%20upper(vendor_name)%20like%20'CARAHSOFT%25'&$order=transaction_date&$limit=100
rehost: no
---

# Checkbook L.A. API response for payment lines of Carahsoft FY 2024-25 (web)

## Citation

City of Los Angeles, Office of the Controller. "Checkbook L.A. API response for payment lines of Carahsoft FY 2024-25." JSON array returned by the open data portal at controllerdata.lacity.org, dataset `pggv-e4fn`, for `fiscal_year` '2025'. Fetched 2026-12-24. https://controllerdata.lacity.org/resource/pggv-e4fn.json?$select=transaction_date,department_name,account_name,description,po_num,dollar_amount&$where=fiscal_year%3D'2025'%20AND%20upper(vendor_name)%20like%20'CARAHSOFT%25'&$order=transaction_date&$limit=100. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Checkbook L.A. API response for payment lines of Carahsoft FY 2024-25.json`.

## Bottom line

- The response has 34 payment lines to vendors whose name starts with CARAHSOFT. They sum to $1,675,496.03 and fall on 4 dates, in 3 purchase orders.
- The City Administrative Officer paid 14 lines, $1,080,468.48, for "CARAHSOFT - SALESFORCE RENEWAL FROM 3-1-25 TO 2-28-26" (purchase order OPO10250000302007).
- The Information Technology Agency paid 17 lines, $588,306.55, for "MODERNIZATION PROJECT." on 2025-02-25. The Harbor Department paid 3 lines, $6,721.00, for software subscription renewals.

## Background

The file is the answer to one query on the City's open data portal, not a published report. The query keeps payment lines of fiscal year 2025 whose vendor name starts with CARAHSOFT, in all departments. It sorts them by `transaction_date`, with a limit of 100 lines. The response has 34 lines, so the limit did not cut it. Each line has the fields `transaction_date`, `department_name`, `account_name`, `description`, `po_num` and `dollar_amount`.

## Key claims

The quotes are cell values from the file. Sums are the sum of the `dollar_amount` values.

- Largest line: `"transaction_date":"2025-04-21T00:00:00.000","department_name":"CITY ADMINISTRATIVE OFFICER","account_name":"CONTRACTUAL SERVICES","description":"CARAHSOFT - SALESFORCE RENEWAL FROM 3-1-25 TO 2-28-26","po_num":"OPO10250000302007","dollar_amount":"572040"`.
- Information Technology Agency, first line: `"description":"MODERNIZATION PROJECT.","po_num":"OPO32250000301180","dollar_amount":"173800"`. All 17 lines carry the date 2025-02-25 and the same description.
- Harbor, first line: `"description":"SOFTWARE RENEWAL CARAHSOFT STAAD. PRO. ADVANCED SELECT SUBSCRIPTIONS INV. # 41768252INV","po_num":"AFE7729","dollar_amount":"4720"`. The 3 Harbor lines carry the date 2024-07-29 and sum to $6,721.00.
- The Salesforce renewal lines carry the dates 2025-04-21 (13 lines) and 2025-04-22 (1 line, $58,510).

## Evidence and method

- A city payment ledger, one row for each payment line. The sums by department agree with [Checkbook L.A. API response for authority numbers of five payees FY 2024-25 (web)](Checkbook%20L.A.%20API%20response%20for%20authority%20numbers%20of%20five%20payees%20FY%202024-25%20%28web%29.md): the City Administrative Officer 14 lines, $1,080,468.48; the Information Technology Agency 17 lines, $588,306.55; Harbor 3 lines, $6,721.00.

## Limits

- The descriptions name a Salesforce renewal, a "MODERNIZATION PROJECT." and engineering software subscriptions. They do not name a cloud capacity, GPU or AI purchase.
- The "MODERNIZATION PROJECT." description does not say what the City modernized or which product it bought.
- The response covers fiscal year 2025 only, and only vendor names that start with CARAHSOFT.
