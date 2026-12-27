---
title: Checkbook L.A. API response for payment lines of Water and Power Oracle numbers 47642 2, 00767 021 and 44717 3 FY 2024-25 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [B, dataset, vendor-payments, city-of-los-angeles, ladwp, oracle]
elements: [B]
origin: web
tier: primary
citable: yes, attributed
url: https://controllerdata.lacity.org/resource/pggv-e4fn.json?%24select=transaction_date%2Cvendor_name%2Cauthority%2Cdepartment_name%2Cdescription%2Caccount_name%2Cfund_name%2Cdollar_amount&%24where=fiscal_year%3D%272025%27+AND+authority+in%28%2747642+++2%27%2C%2700767+021%27%2C%2744717+++3%27%29&%24order=authority%2Ctransaction_date&%24limit=200
rehost: no
---

# Checkbook L.A. API response for payment lines of Water and Power Oracle numbers 47642 2, 00767 021 and 44717 3 FY 2024-25 (web)

## Citation

City of Los Angeles, Office of the Controller. "Checkbook L.A. API response for payment lines of Water and Power Oracle numbers 47642 2, 00767 021 and 44717 3 FY 2024-25." JSON array returned by the open data portal at controllerdata.lacity.org, dataset `pggv-e4fn`, for `fiscal_year` '2025'. Fetched 2026-12-24. https://controllerdata.lacity.org/resource/pggv-e4fn.json?%24select=transaction_date%2Cvendor_name%2Cauthority%2Cdepartment_name%2Cdescription%2Caccount_name%2Cfund_name%2Cdollar_amount&%24where=fiscal_year%3D%272025%27+AND+authority+in%28%2747642+++2%27%2C%2700767+021%27%2C%2744717+++3%27%29&%24order=authority%2Ctransaction_date&%24limit=200. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Checkbook L.A. API response for payment lines of Water and Power Oracle numbers 47642 2, 00767 021 and 44717 3 FY 2024-25.json`.

## Bottom line

- The response has 56 payment lines of the Department of Water and Power (LADWP) in fiscal year 2024-25. They sum to $10,597,684.32.
- All 56 lines are to Oracle. 23 lines to Oracle Corporation under `authority` 47642 2 sum to $8,142,831.67, all with the description "PROFESSIONAL SERVICES".
- 29 lines to Oracle America, Inc. under `authority` 00767 021 sum to $2,398,229.34. Four lines to Oracle Corporation under `authority` 44717 3 sum to $56,623.31.

## Background

The file is the answer to one query on the City's open data portal, not a published report. The query keeps lines of fiscal year 2025 (the City's year that ends June 30, 2025) whose `authority` is one of three values. It sorts them by `authority` and date, with a limit of 200 lines. The response has 56 lines, so the limit did not cut it. Each line has the fields `transaction_date`, `vendor_name`, `authority`, `department_name`, `description`, `account_name`, `fund_name` and `dollar_amount`.

## Key claims

The quotes are rows and cell values from the file.

- Largest line: `{"transaction_date":"2024-09-13T00:00:00.000","vendor_name":"ORACLE AMERICA, INC","authority":"00767 021","department_name":"WATER AND POWER","description":"MATERIALS AND SUPPLIES","account_name":"POWER REVENUE FUND","fund_name":"POWER REVENUE FUND","dollar_amount":"1790534.53"}`.
- The largest line to Oracle Corporation: `{"transaction_date":"2024-09-23T00:00:00.000","vendor_name":"ORACLE CORPORATION","authority":"47642   2","department_name":"WATER AND POWER","description":"PROFESSIONAL SERVICES","account_name":"POWER REVENUE FUND","fund_name":"POWER REVENUE FUND","dollar_amount":"1066023.82"}`.
- The two lines of Oracle America, Inc. that are not "MATERIALS AND SUPPLIES" have `"description":"OTHER OUTSIDE SERVICES"` and `"dollar_amount":"14143.05"` and `"dollar_amount":"14143.06"`.
- Every line has `"department_name":"WATER AND POWER"`, `"account_name":"POWER REVENUE FUND"` and `"fund_name":"POWER REVENUE FUND"`.
- The smallest line is `"dollar_amount":"58.74"` (2024-10-15, `authority` 00767 021). The first date is 2024-07-05 and the last is 2025-06-18.

## Evidence and method

- A city payment ledger, one row for each payment line. The response has 56 rows.
- Sums by `authority` and vendor name:
  - 00767 021, Oracle America, Inc.: 29 lines, $2,398,229.34. 27 lines are "MATERIALS AND SUPPLIES" and 2 lines are "OTHER OUTSIDE SERVICES".
  - 44717 3, Oracle Corporation: 4 lines, $56,623.31. All are "MATERIALS AND SUPPLIES".
  - 47642 2, Oracle Corporation: 23 lines, $8,142,831.67. All are "PROFESSIONAL SERVICES".
- The three sums agree with the fiscal year 2025 rows of [Checkbook L.A. API response for Water and Power Oracle and Mythics numbers by fiscal year, FY 2018 to FY 2027 (web)](Checkbook%20L.A.%20API%20response%20for%20Water%20and%20Power%20Oracle%20and%20Mythics%20numbers%20by%20fiscal%20year%2C%20FY%202018%20to%20FY%202027%20%28web%29.md).
- Two pairs of lines repeat the same date, `authority` and amount: $1,412.84 on 2024-10-15 and $47,345.54 on 2024-10-16, both under 00767 021. The file does not say why.
- The response has 0 lines with a zero or negative amount.

## Limits

- The `description` field gives an accounting category, not the item bought. "MATERIALS AND SUPPLIES" and "PROFESSIONAL SERVICES" do not say if a line is software, cloud or support.
- The response holds three `authority` values only. It is not all Oracle payments of the Department.
- The response does not link an `authority` number to a contract document.
- It shows no purchase of GPU time and no AI service by name.
