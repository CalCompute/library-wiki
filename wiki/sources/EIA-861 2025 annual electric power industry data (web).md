---
title: EIA-861 2025 annual electric power industry data (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [B, electricity, energy-cost, dataset, california, utilities]
elements: [B]
origin: web
tier: primary
citable: yes
url: https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip
rehost: yes
---

# EIA-861 2025 annual electric power industry data (web)

## Citation

U.S. Energy Information Administration (EIA). "Form EIA-861, Annual Electric Power Industry Report: detailed data files, 2025" (f8612025.zip). Released Oct. 7, 2026. https://www.eia.gov/electricity/data/eia861/zip/f8612025.zip. Read 2026-12-19. Copy: `raw/web/2026-12-19 EIA-861 2025 annual electric power industry data.zip`, with a Markdown copy beside it (about 5.5 MB, and over the size that the site parses; the site links to the original).

## Bottom line

- The zip holds 23 files: the 2025 data of Form EIA-861 for the 50 states, the District of Columbia and the U.S. territories, with the 2024 form and instructions.
- The sales file gives revenue, sales (megawatthours) and customers for each utility, state and sector. The average bill file gives the price, use and bill for each state. The service territory file lists the counties that each utility serves.
- California's 2025 average residential price is 31.352421 cents per kilowatthour, and its average monthly residential bill is $154.73387.

## Background

Form EIA-861 is a yearly survey of U.S. electric utilities. EIA's release note of Oct. 7, 2026 says the data tables "include annual electric sales, revenue, and average price data through 2025 for the 50 states, the District of Columbia, and U.S. territories."

The state averages in [EIA Electric Power Annual Table 2.10 average price by state 2025 (web)](EIA%20Electric%20Power%20Annual%20Table%202.10%20average%20price%20by%20state%202025%20%28web%29.md) come from this survey.

## Key claims

- The release note says the files include "Electricity sales, revenue, and prices", "Net metering", "Distribution system reliability", "Service territories" and "Average monthly bill". (What's New 2025, file list)
- Average monthly residential bill, California: "| California | 14371581 | 493.53086 | 31.352421 | 154.73387 |". The columns are number of customers, average monthly consumption (kWh), average price (cents/kWh) and average monthly bill (dollars). (Average_Bill_2025.xlsx, sheet Residential)
- Same sheet, U.S. total: "| U.S. Total | 144800940 | 874.2755 | 17.23458 | 150.67771 |". (Average_Bill_2025.xlsx, sheet Residential)
- Commercial, California: "| California | 1775143 | 5359.6857 | 26.164174 | 1402.3175 |". Industrial, California: "| California | 145404 | 24634.414 | 20.96176 | 5163.8068 |". (Average_Bill_2025.xlsx)
- The sales file has these first columns for each utility and state: "Data Year | Utility Number | Utility Name | Part | Service Type". Revenues are in "Thousand Dollars" and sales in "Megawatthours". (Sales_Ult_Cust_2025.xlsx)
- Pacific Gas & Electric Co., first columns and the residential revenues, sales and customers: "| 2025 | 14328 | Pacific Gas & Electric Co. | A | Bundled | O | CA | Investor Owned | CISO | 3628763 | 9672473 | 1738444 |" for residential revenues, sales and customers. (Sales_Ult_Cust_2025.xlsx)
- Southern California Edison Co., same columns: "| 2025 | 17609 | Southern California Edison Co | A | Bundled | O | CA | Investor Owned | CISO | 5835680 | 18538826 | 3262177 |". (Sales_Ult_Cust_2025.xlsx)
- Los Angeles Department of Water & Power, same columns: "| 2025 | 11208 | Los Angeles Department of Water & Power | A | Bundled | O | CA | Municipal | LDWP | 2109852.4 | 7966454 | 1415602 |". (Sales_Ult_Cust_2025.xlsx)
- The service territory file lists a utility and a county in each row, for example "| 2025 | 14328 | Pacific Gas & Electric Co. | NaN | CA | Alameda |" and "| 2025 | 16088 | City of Riverside - (CA) | NaN | CA | Riverside |". (Service_Territory_2025.xlsx, sheet Counties_States)

## Evidence and method

Federal statistics from a utility survey, in Excel files. The sales file marks each row as observed or imputed. The Markdown copy is a conversion of every sheet: read the Excel originals in the zip for exact cell values.

## Limits

- The files give no price for a utility. A price for one utility needs the revenue divided by the sales. This page does not work it out.
- The service territory file lists counties, not cities or street addresses. A county can have more than one utility. It does not say which utility serves a campus or a laboratory.
- The files give no tariff or contract rate. A data center or a campus can pay a rate that differs from the average of its sector.
- The zip holds the 2024 form and its instructions, not the 2025 form.
