---
title: Open FI$Cal Monthly Vendor Transaction Files list (web)
type: source
created: 2026-12-07
updated: 2026-12-07
source_count: 1
tags: [B, fiscal, open-fiscal, state-spending, vendor-payments, open-data, california]
elements: [B]
origin: web
tier: primary
citable: yes
url: https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/MonthlyVendorTransactionPointer/MonthlyVendorTransactionPointer.csv
rehost: no
---

# Open FI$Cal Monthly Vendor Transaction Files list (web)

## Citation

FI$Cal (Financial Information System for California). "MonthlyVendorTransactionPointer.csv." Data file behind the Open FI$Cal Monthly Vendor Transaction Files page, no date; all rows give an upload date of 2026-08-01. https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/MonthlyVendorTransactionPointer/MonthlyVendorTransactionPointer.csv. Cached copy: `.cache/web/2026-12-07 Open FI$Cal Monthly Vendor Transaction Files list.md`. Fetched 2026-12-07. Read 2026-12-07.

## Bottom line

- The file is the full list of the Open FI$Cal monthly vendor transaction files: 119 rows, from Vendor_FY16P01.csv to Vendor_FY25P11.csv.
- Each row gives a file name, an upload date, a file size and a download address.
- The files for fiscal year 2025 are 105 MB to 136 MB each. The files for fiscal year 2016 are 4 MB to 9 MB each.

## Background

FI$Cal is the state's financial system. Its public site, Open FI$Cal, shows this list as a table on [Open FI$Cal Monthly Vendor Transaction Files page (web)](Open%20FI%24Cal%20Monthly%20Vendor%20Transaction%20Files%20page%20%28web%29.md). Each listed file holds spending transactions with vendor names for one fiscal period. The rules for the data are in [Open FI$Cal Transparency Data Handbook 2026-05-22 (web)](Open%20FI%24Cal%20Transparency%20Data%20Handbook%202026-05-22%20%28web%29.md).

## Key claims

- Header: "FileName | UploadDate | FileSize | Download" (row 1)
- First row: "Vendor_FY25P11.csv | 2026-08-01 | 127 MB" (row 2)
- "Vendor_FY25P04.csv | 2026-08-01 | 134 MB" (row 9)
- Last row: "Vendor_FY16P01.csv | 2026-08-01 | 4 MB" (row 120)
- Each file has an address under "https://adwoutputfilesadlsstore.blob.core.windows.net/transparency/MonthlyVendorTransactionFiles/". (Download column)

## Evidence and method

A machine-readable index file in comma-separated values (CSV) format. It lists files only. The page reads the list and does not open the monthly files.

## Limits

- The list holds no spending figures. The figures are in the monthly files, which this page does not read.
- The file does not define "FY" and "P". The page does not work out which calendar month each file covers.
- The source is not rehosted. Its address is above.
