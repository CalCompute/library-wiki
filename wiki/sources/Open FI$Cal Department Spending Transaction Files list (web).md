---
title: Open FI$Cal Department Spending Transaction Files list (web)
type: source
created: 2026-12-07
updated: 2026-12-07
source_count: 1
tags: [B, fiscal, open-fiscal, state-spending, open-data, california]
elements: [B]
origin: web
tier: primary
citable: yes
url: https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentSpendingTransactionPointer/DepartmentSpendingTransactionPointer.csv
rehost: no
---

# Open FI$Cal Department Spending Transaction Files list (web)

## Citation

FI$Cal (Financial Information System for California). "DepartmentSpendingTransactionPointer.csv." Data file behind the Open FI$Cal Department Spending Transaction Files page, no date; all rows give an upload date of 2026-08-01. https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentSpendingTransactionPointer/DepartmentSpendingTransactionPointer.csv. Cached copy: `.cache/web/2026-12-07 Open FI$Cal Department Spending Transaction Files list.md`. Fetched 2026-12-07. Read 2026-12-07.

## Bottom line

- The file is the full list of the Open FI$Cal department spending transaction files. It has 1,424 rows: one file for each department and fiscal year, from FY16 to FY25.
- It names 188 departments by a four-digit code and a short name, for example "7502_DepartmentofTechnology".
- Each row gives a file name, an upload date, a file size and a download address.

## Background

FI$Cal is the state's financial system. Its public site, Open FI$Cal, lists these files on its Department Spending Transaction Files page. The [Open FI$Cal Download Expenditures page (web)](Open%20FI%24Cal%20Download%20Expenditures%20page%20%28web%29.md) describes them as "All spending transactions, without vendor name, divided by department". The rules for the data are in [Open FI$Cal Transparency Data Handbook 2026-05-22 (web)](Open%20FI%24Cal%20Transparency%20Data%20Handbook%202026-05-22%20%28web%29.md).

## Key claims

- Header: "FileName | UploadDate | FileSize | Download" (row 1)
- First row: "Spending_9671_EqtyClmsCAVctmCompGovClm_FY25.csv | 2026-08-01 | 2 KB" (row 2)
- "Spending_7502_DepartmentofTechnology_FY25.csv | 2026-08-01 | 118 MB" and "Spending_7502_DepartmentofTechnology_FY23.csv | 2026-08-01 | 2 MB" (Department of Technology rows)
- "Spending_6440_UniversityofCalifornia_FY25.csv | 2026-08-01 | 238 KB" (University of California rows)
- "Spending_3360_EnergyResourcesConservation_FY25.csv | 2026-08-01 | 96 MB" (Energy Resources Conservation rows)
- Last row: "Spending_0250_JudicialBranch_FY18.csv | 2026-08-01 | 50 MB" (row 1425)
- Each file has an address under "https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/DepartmentSpendingTransactionFiles/". (Download column)

## Evidence and method

A machine-readable index file in comma-separated values (CSV) format. It lists files only. The page counts its rows and its distinct department codes, and does not open the listed files.

## Limits

- The list holds no spending figures. The figures are in the department files, which this page does not read.
- The number of files for each fiscal year differs: 41 for FY16 and 180 for FY25. The list does not say why. A department that does not use FI$Cal for its accounting has no file, by [Open FI$Cal Transparency Data Handbook 2026-05-22 (web)](Open%20FI%24Cal%20Transparency%20Data%20Handbook%202026-05-22%20%28web%29.md), section 4.1.
- The Department of Technology files are 2 MB for FY20 to FY23 and 118 MB to 138 MB for FY24 and FY25. The list does not say why.
- The download page gives the department part of a file name as "BU\_XXXXXX…." format. The listed names use a four-digit code and a short name.
- The source is not rehosted. Its address is above.
