---
title: IMF DataMapper API GDP current prices NGDPD (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, imf, gdp, data-file, international-comparison]
elements: [A]
origin: web
tier: primary
citable: yes, attributed
url: https://www.imf.org/external/datamapper/api/v1/NGDPD/USA/CHN/DEU/JPN/IND/GBR
rehost: no
---

# IMF DataMapper API GDP current prices NGDPD (web)

## Citation

International Monetary Fund (IMF). DataMapper API, indicator NGDPD, "values" file. JSON data file, no date and no title in the file. https://www.imf.org/external/datamapper/api/v1/NGDPD/USA/CHN/DEU/JPN/IND/GBR. Fetched 2026-12-20. Not rehosted. The file is data, not prose.

## Bottom line

- The file gives one value for each year from 1980 to 2031 for indicator `NGDPD`, for 229 country and region codes. The address asks for six countries, and the file holds every code.
- For 2025, it gives `USA` 30861.3, `CHN` 19626.191, `DEU` 5115.594, `JPN` 4453.094, `IND` 3908.964 and `GBR` 4012.224.
- The file has no label, no unit and no date of issue. The row that queued it names the indicator "GDP current prices".

## Background

The IMF publishes the DataMapper site and its API. The Governor's office cites IMF World Economic Outlook figures when it calls California the fourth-largest economy: [Governor California 4th largest economy 2025-04-23 (web)](Governor%20California%204th%20largest%20economy%202025-04-23%20%28web%29.md). This file is the IMF's own series for national economies. It has no entry for California.

## Key claims

The file is a data file with one `values` object and one `api` object. Each quotation is a string in the file.

- `"api":{"version":"1","output-method":"json"}`. The file has the top-level keys `values` and `api`, and `values` has the single indicator `"NGDPD"`.
- United States: `"2024":29381.025`, `"2025":30861.3`, `"2026":32642.373`.
- China: `"2024":18928.994`, `"2025":19626.191`, `"2026":21546.403`.
- Germany: `"2024":4746.909`, `"2025":5115.594`, `"2026":5471.299`.
- Japan: `"2024":4207.63`, `"2025":4453.094`, `"2026":4341.986`.
- India: `"2024":3759.774`, `"2025":3908.964`, `"2026":4060.207`.
- United Kingdom: `"2024":3713.618`, `"2025":4012.224`, `"2026":4268.446`.
- The last year in the file for `USA` is `"2031":39960.668`.

## Evidence and method

A machine-readable data file from the IMF. It gives values by code and year. It does not state its method, its vintage or which years are estimates. The IMF's own pages state those.

## Limits

- The file gives no unit. It does not say that the values are billions of U.S. dollars, and it does not define `NGDPD`.
- It does not mark years as actual or projected.
- It has no value for California or for any U.S. state.
- Its 2024 value for Japan (4207.63) differs from the "$4.02 trillion" for Japan in [Governor California 4th largest economy 2025-04-23 (web)](Governor%20California%204th%20largest%20economy%202025-04-23%20%28web%29.md), which cites the IMF's 2024 World Economic Outlook data. The file does not say when the IMF issued it, so the library does not say which is later.
