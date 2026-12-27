---
title: Checkbook L.A. API response for payment lines of Water and Power number 47642 2 after 2024-10-19 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [B, dataset, vendor-payments, city-of-los-angeles, ladwp, oracle]
elements: [B]
origin: web
tier: primary
citable: yes, attributed
url: https://controllerdata.lacity.org/resource/pggv-e4fn.json?%24select=transaction_date%2Cvendor_name%2Cauthority%2Cdescription%2Caccount_name%2Cdollar_amount&%24where=department_name%3D%27WATER%20AND%20POWER%27%20AND%20authority%20like%20%2747642%25%27%20AND%20transaction_date%3E%3D%272024-10-20T00%3A00%3A00%27&%24order=transaction_date&%24limit=200
rehost: no
---

# Checkbook L.A. API response for payment lines of Water and Power number 47642 2 after 2024-10-19 (web)

## Citation

City of Los Angeles, Office of the Controller. "Checkbook L.A. API response for payment lines of Water and Power number 47642 2 after 2024-10-19." JSON array returned by the open data portal at controllerdata.lacity.org, dataset `pggv-e4fn`. Fetched 2026-12-24. https://controllerdata.lacity.org/resource/pggv-e4fn.json?%24select=transaction_date%2Cvendor_name%2Cauthority%2Cdescription%2Caccount_name%2Cdollar_amount&%24where=department_name%3D%27WATER%20AND%20POWER%27%20AND%20authority%20like%20%2747642%25%27%20AND%20transaction_date%3E%3D%272024-10-20T00%3A00%3A00%27&%24order=transaction_date&%24limit=200. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Checkbook L.A. API response for payment lines of Water and Power number 47642 2 after 2024-10-19.json`.

## Bottom line

- The response has 24 payment lines of the Department of Water and Power (LADWP) to Oracle Corporation under `authority` 47642 2. They sum to $5,132,832.78.
- The lines run from 2024-10-29 to 2025-12-17. Every line has the description "PROFESSIONAL SERVICES".
- The largest line is $701,704.97 (2024-10-29). The last line is $111,995.47 (2025-12-17).

## Background

The file is the answer to one query on the City's open data portal, not a published report. The query keeps lines of the Department of Water and Power whose `authority` starts with 47642 and whose `transaction_date` is on or after 2024-10-20. It sorts them by date, with a limit of 200 lines. The response has 24 lines, so the limit did not cut it. Each line has the fields `transaction_date`, `vendor_name`, `authority`, `description`, `account_name` and `dollar_amount`. The department is in the query, not in the response.

## Key claims

The quotes are rows and cell values from the file.

- First line: `{"transaction_date":"2024-10-29T00:00:00.000","vendor_name":"ORACLE CORPORATION","authority":"47642   2","description":"PROFESSIONAL SERVICES","account_name":"POWER REVENUE FUND","dollar_amount":"701704.97"}`.
- Last line: `{"transaction_date":"2025-12-17T00:00:00.000","vendor_name":"ORACLE CORPORATION","authority":"47642   2","description":"PROFESSIONAL SERVICES","account_name":"POWER REVENUE FUND","dollar_amount":"111995.47"}`.
- Four lines on 2025-01-15 have `"dollar_amount":"469106.72"`, `"dollar_amount":"431233.66"`, `"dollar_amount":"32391"` and `"dollar_amount":"12299.05"`.
- Lines from 2024-10-29 to 2025-06-18: 15 lines, $3,714,901.72. Lines from 2025-07-03 to 2025-12-17: 9 lines, $1,417,931.06.

## Evidence and method

- A city payment ledger, one row for each payment line. The response has 24 rows. All have the vendor name "ORACLE CORPORATION" and the account name "POWER REVENUE FUND".
- The 15 lines to 2025-06-18 are also in [Checkbook L.A. API response for payment lines of Water and Power Oracle numbers 47642 2, 00767 021 and 44717 3 FY 2024-25 (web)](Checkbook%20L.A.%20API%20response%20for%20payment%20lines%20of%20Water%20and%20Power%20Oracle%20numbers%2047642%202%2C%2000767%20021%20and%2044717%203%20FY%202024-25%20%28web%29.md). The amounts and dates agree. The 9 lines from 2025-07-03 agree with the fiscal year 2026 row for `authority` 47642 2 in [Checkbook L.A. API response for Water and Power Oracle and Mythics numbers by fiscal year, FY 2018 to FY 2027 (web)](Checkbook%20L.A.%20API%20response%20for%20Water%20and%20Power%20Oracle%20and%20Mythics%20numbers%20by%20fiscal%20year%2C%20FY%202018%20to%20FY%202027%20%28web%29.md) (9 lines, $1,417,931.06).
- The response has 0 lines with a zero or negative amount.

## Limits

- The `description` field gives an accounting category. It does not say what the City bought.
- The response holds one `authority` number only. It is not all Oracle payments of the Department.
- The response does not link the number to a contract document. It has no line after 2025-12-17.
- It shows no purchase of GPU time and no AI service by name.
