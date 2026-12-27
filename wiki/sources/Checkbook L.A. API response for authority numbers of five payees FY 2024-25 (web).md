---
title: Checkbook L.A. API response for authority numbers of five payees FY 2024-25 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [B, dataset, vendor-payments, city-of-los-angeles, insight-public-sector, oracle, mythics, carahsoft]
elements: [B]
origin: web
tier: primary
citable: yes, attributed
url: https://controllerdata.lacity.org/resource/pggv-e4fn.json?%24select=vendor_name%2Cauthority%2Cauthority_name%2Cdepartment_name%2Ccount%28%2A%29+as+lines%2Csum%28dollar_amount%29+as+amount&%24where=fiscal_year%3D%272025%27+AND+%28upper%28vendor_name%29+like+%27INSIGHT+PUBLIC%25%27+OR+upper%28vendor_name%29+like+%27MYTHICS%25%27+OR+upper%28vendor_name%29+like+%27CARAHSOFT%25%27+OR+upper%28vendor_name%29+like+%27ORACLE+AMERICA%25%27+OR+upper%28vendor_name%29+like+%27ORACLE+CORP%25%27%29&%24group=vendor_name%2Cauthority%2Cauthority_name%2Cdepartment_name&%24limit=5000&%24order=vendor_name%2Cauthority%2Cdepartment_name
rehost: no
---

# Checkbook L.A. API response for authority numbers of five payees FY 2024-25 (web)

## Citation

City of Los Angeles, Office of the Controller. "Checkbook L.A. API response for authority numbers of five payees FY 2024-25." JSON array returned by the open data portal at controllerdata.lacity.org, dataset `pggv-e4fn`, for `fiscal_year` '2025'. Fetched 2026-12-24. https://controllerdata.lacity.org/resource/pggv-e4fn.json?%24select=vendor_name%2Cauthority%2Cauthority_name%2Cdepartment_name%2Ccount%28%2A%29+as+lines%2Csum%28dollar_amount%29+as+amount&%24where=fiscal_year%3D%272025%27+AND+%28upper%28vendor_name%29+like+%27INSIGHT+PUBLIC%25%27+OR+upper%28vendor_name%29+like+%27MYTHICS%25%27+OR+upper%28vendor_name%29+like+%27CARAHSOFT%25%27+OR+upper%28vendor_name%29+like+%27ORACLE+AMERICA%25%27+OR+upper%28vendor_name%29+like+%27ORACLE+CORP%25%27%29&%24group=vendor_name%2Cauthority%2Cauthority_name%2Cdepartment_name&%24limit=5000&%24order=vendor_name%2Cauthority%2Cdepartment_name. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Checkbook L.A. API response for authority numbers of five payees FY 2024-25.json`.

## Bottom line

- The response has 96 grouped rows. They sum to $91,222,512.07 over 4,213 payment lines. Four vendor groups: INSIGHT PUBLIC $56,282,622.93; ORACLE $32,202,790.50; CARAHSOFT $1,675,496.03; MYTHICS $1,061,602.61.
- Only 24 of the 96 rows have an `authority` value. Fifteen are Water and Power rows (117 lines, $29,430,048.32), all Oracle. Nine are Insight rows with codes that start BAD, BAE or BO. The other 72 rows have none.
- The largest Oracle rows: ORACLE CORPORATION, authority "47372B  6", 15 lines, $8,847,892.87; "47642   2", 23 lines, $8,142,831.67.

## Background

The file is the answer to one query on the City's open data portal, not a published report. The query keeps payment lines of fiscal year 2025 whose vendor name starts with INSIGHT PUBLIC, MYTHICS, CARAHSOFT, ORACLE AMERICA or ORACLE CORP. It counts lines and sums `dollar_amount` for each group of vendor name, `authority`, `authority_name` and department, with a limit of 5,000 rows. The response has 96 rows, so the limit did not cut it.

## Key claims

The quotes are cell values from the file. Sums are the sum of the `amount` values.

- Largest row by amount: `"vendor_name":"ORACLE CORPORATION","authority":"47372B  6","authority_name":"ORACLE CORPORATION","department_name":"WATER AND POWER","lines":"15","amount":"8847892.87"`.
- Second: `"vendor_name":"ORACLE CORPORATION","authority":"47642   2","authority_name":"ORACLE CORPORATION","department_name":"WATER AND POWER","lines":"23","amount":"8142831.67"`.
- Third: `"vendor_name":"ORACLE AMERICA, INC","authority":"08039A  5","authority_name":"ORACLE AMERICA, INC","department_name":"WATER AND POWER","lines":"9","amount":"4695115.56"`.
- Library: `"authority":"BO202418","authority_name":"OPEN ORDER","department_name":"LIBRARY","lines":"56","amount":"1316155.69"` and `"authority":"BO202325","authority_name":"OPEN ORDER","department_name":"LIBRARY","lines":"3","amount":"63326.76"`.
- Harbor Department: 6 rows, 319 lines, $2,897,624.93. Examples: `"vendor_name":"INSIGHT PUBLIC SECTOR, INC.","authority_name":"INSIGHT PUBLIC SECTOR, INC.","department_name":"HARBOR","lines":"235","amount":"1541030.50"` and `"vendor_name":"MYTHICS LLC","authority_name":"MYTHICS LLC","department_name":"HARBOR","lines":"22","amount":"577717.00"`.
- Vendor groups, by first word of the vendor name:
  - Insight 56 rows, 3,341 lines, $56,282,622.93
  - Oracle 30 rows, 749 lines, $32,202,790.50
  - Mythics 7 rows, 89 lines, $1,061,602.61
  - Carahsoft 3 rows, 34 lines, $1,675,496.03.

## Evidence and method

- A city payment ledger, grouped by vendor, authority number and department. The same vendor appears under several spellings, such as "INSIGHT PUBLIC SECTOR INC", "INSIGHT PUBLIC SECTOR INC." and "INSIGHT PUBLIC SECTOR, INC.", and each spelling is a separate row.
- The Insight total agrees with the Insight row of [Checkbook L.A. API response for cloud providers and resellers FY 2024-25 (web)](Checkbook%20L.A.%20API%20response%20for%20cloud%20providers%20and%20resellers%20FY%202024-25%20%28web%29.md) ($56,282,622.93). The ORACLE CORPORATION rows ($17,047,347.85, all Water and Power) and the ORACLE AMERICA rows ($15,155,442.65) agree with its Oracle rows.
- Three more responses of the same day agree for each vendor: [Insight by purchase order prefix](Checkbook%20L.A.%20API%20response%20for%20Insight%20Public%20Sector%20payments%20outside%20the%20Harbor%20Department%20by%20purchase%20order%20prefix%20FY%202024-25%20%28web%29.md), [Mythics payment lines](Checkbook%20L.A.%20API%20response%20for%20Mythics%20payment%20lines%20outside%20the%20Harbor%20Department%20FY%202024-25%20%28web%29.md) and [Carahsoft payment lines](Checkbook%20L.A.%20API%20response%20for%20payment%20lines%20of%20Carahsoft%20FY%202024-25%20%28web%29.md).

## Limits

- Only the Water and Power Oracle rows and 9 Insight rows carry an `authority` value. The response does not say what the values mean, and it does not link one to a contract document.
- The Harbor rows have an `authority_name` equal to the vendor name and no `authority`.
- The response gives no description, so it does not show what each payee sold. It names no cloud capacity, GPU time or AI service.
- The vendor name filter leaves out other Oracle names and other resellers.
