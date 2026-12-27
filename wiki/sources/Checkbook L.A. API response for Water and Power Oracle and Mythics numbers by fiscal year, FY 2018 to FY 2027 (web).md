---
title: Checkbook L.A. API response for Water and Power Oracle and Mythics numbers by fiscal year, FY 2018 to FY 2027 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [B, dataset, vendor-payments, city-of-los-angeles, ladwp, oracle, mythics]
elements: [B]
origin: web
tier: primary
citable: yes, attributed
url: https://controllerdata.lacity.org/resource/pggv-e4fn.json?%24select=fiscal_year%2Cvendor_name%2Cauthority%2Ccount%28%2A%29%20as%20lines%2Csum%28dollar_amount%29%20as%20total%2Cmin%28transaction_date%29%20as%20first%2Cmax%28transaction_date%29%20as%20last&%24where=department_name%3D%27WATER%20AND%20POWER%27%20AND%20%28authority%20like%20%2747642%25%27%20OR%20authority%20like%20%2700767%25%27%20OR%20authority%20like%20%2744717%25%27%20OR%20authority%20like%20%2708039%25%27%20OR%20authority%20like%20%2741260%25%27%20OR%20authority%20like%20%2726139%25%27%20OR%20authority%20like%20%2744972%25%27%20OR%20authority%20like%20%2700430%25%27%20OR%20authority%20like%20%2748567%25%27%20OR%20authority%20like%20%2741954%25%27%20OR%20authority%20like%20%2742411%25%27%29&%24group=fiscal_year%2Cvendor_name%2Cauthority&%24order=authority%2Cfiscal_year&%24limit=300
rehost: no
---

# Checkbook L.A. API response for Water and Power Oracle and Mythics numbers by fiscal year, FY 2018 to FY 2027 (web)

## Citation

City of Los Angeles, Office of the Controller. "Checkbook L.A. API response for Water and Power Oracle and Mythics numbers by fiscal year, FY 2018 to FY 2027." JSON array returned by the open data portal at controllerdata.lacity.org, dataset `pggv-e4fn`. Fetched 2026-12-24. https://controllerdata.lacity.org/resource/pggv-e4fn.json?%24select=fiscal_year%2Cvendor_name%2Cauthority%2Ccount%28%2A%29%20as%20lines%2Csum%28dollar_amount%29%20as%20total%2Cmin%28transaction_date%29%20as%20first%2Cmax%28transaction_date%29%20as%20last&%24where=department_name%3D%27WATER%20AND%20POWER%27%20AND%20%28authority%20like%20%2747642%25%27%20OR%20authority%20like%20%2700767%25%27%20OR%20authority%20like%20%2744717%25%27%20OR%20authority%20like%20%2708039%25%27%20OR%20authority%20like%20%2741260%25%27%20OR%20authority%20like%20%2726139%25%27%20OR%20authority%20like%20%2744972%25%27%20OR%20authority%20like%20%2700430%25%27%20OR%20authority%20like%20%2748567%25%27%20OR%20authority%20like%20%2741954%25%27%20OR%20authority%20like%20%2742411%25%27%29&%24group=fiscal_year%2Cvendor_name%2Cauthority&%24order=authority%2Cfiscal_year&%24limit=300. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Checkbook L.A. API response for Water and Power Oracle and Mythics numbers by fiscal year, FY 2018 to FY 2027.json`.

## Bottom line

- The response has 35 grouped rows. They sum to $88,793,358.30 over 487 payment lines, paid by the Department of Water and Power (LADWP) from fiscal year 2018 to fiscal year 2026.
- Oracle America, Inc. holds $66,313,770.25 (381 lines). Oracle Corporation holds $21,228,516.16 (94 lines). Mythics holds $1,192,899.57 (9 lines).
- The yearly sums rise from $3,276,941.01 in fiscal year 2020 to $19,481,025.18 in fiscal year 2025. The response says nothing about what the payments bought.

## Background

The file is the answer to one query on the City's open data portal, not a published report. The query keeps payments of the Department of Water and Power. A payment must have an `authority` field that starts with one of 11 numbers. The query groups them by fiscal year, vendor name and `authority`. Each group has a count of lines (`lines`), the sum of `dollar_amount` (`total`) and the first and last transaction dates. The query asks for fiscal years 2018 to 2027.

## Key claims

The quotes are rows and cell values from the file. Sums in this page add the `total` values.

- Mythics, fiscal year 2026: `{"fiscal_year":"2026","vendor_name":"MYTHICS","authority":"00430   6","lines":"6","total":"796269.21","first":"2026-03-30T00:00:00.000","last":"2026-06-22T00:00:00.000"}`.
- Largest row by `total`: `{"fiscal_year":"2025","vendor_name":"ORACLE CORPORATION","authority":"47642   2","lines":"23","total":"8142831.67","first":"2024-07-05T00:00:00.000","last":"2025-06-18T00:00:00.000"}`.
- Next two rows by `total`: `"authority":"00767 021","lines":"56","total":"7493699.93"` (fiscal year 2023, Oracle America, Inc.) and `"authority":"00767   6","lines":"33","total":"7393726.02"` (fiscal year 2018, Oracle America, Inc.).
- The most recent payment date is in this row: `{"fiscal_year":"2026","vendor_name":"ORACLE AMERICA, INC","authority":"42411   6","lines":"5","total":"1778374.40","first":"2026-06-03T00:00:00.000","last":"2026-06-24T00:00:00.000"}`.
- Sum of all rows for each fiscal year, with the count of lines:
  - 2018: $7,424,621.44 (35 lines); 2019: $6,434,971.21 (36); 2020: $3,276,941.01 (25).
  - 2021: $5,011,099.29 (24); 2022: $5,419,104.70 (35); 2023: $13,570,024.51 (86).
  - 2024: $11,975,193.37 (79); 2025: $19,481,025.18 (82); 2026: $16,200,377.59 (85).
- Two rows name a vendor that is not Oracle or Mythics: `{"fiscal_year":"2018","vendor_name":"HOPE SAFETY SUPPLY","authority":"41954   8","lines":"2","total":"30895.42"` and `{"fiscal_year":"2019","vendor_name":"BOBLIEB","authority":"42411   9","lines":"1","total":"27276.9"`.

## Evidence and method

- A city payment ledger, grouped by a query. The response has 35 rows, 17 `authority` values and 5 vendor names.
- The 11 `authority` prefixes in the query are 47642, 00767, 44717, 08039, 41260, 26139, 44972, 00430, 48567, 41954 and 42411. The response has no row for 44972.
- The response has no row for fiscal year 2027.
- The sums above add every row, including the two rows that are not Oracle or Mythics.
- The response has 0 rows with a zero or negative `total`.

## Limits

- The response has no payment description. A row does not say what the City bought.
- The response is a filter on `authority` numbers. It is not all payments to Oracle or Mythics. The page [Checkbook L.A. API response for cloud providers and resellers FY 2024-25 (web)](Checkbook%20L.A.%20API%20response%20for%20cloud%20providers%20and%20resellers%20FY%202024-25%20%28web%29.md) groups by vendor name and department. It shows 42 lines for Oracle Corporation in Water and Power. This response shows 27 lines for Oracle Corporation in fiscal year 2025, because it keeps only the `authority` numbers of the query.
- The `fiscal_year` value is the City's. Fiscal year 2026 holds dates from 2025-07-03 to 2026-06-24.
- The response does not link an `authority` number to a contract document, a cloud service or an AI service.
- It shows no purchase of GPU time and no AI service by name.
