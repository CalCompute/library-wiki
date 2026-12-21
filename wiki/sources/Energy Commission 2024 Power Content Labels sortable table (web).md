---
title: Energy Commission 2024 Power Content Labels sortable table (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, B, california-energy-commission, electricity, utilities, emissions, dataset, california]
elements: [A, B]
origin: web
tier: primary
citable: yes
url: https://www.energy.ca.gov/sites/default/files/2026-01/2024_Power_Content_Labels_Sortable_Table_updated_01-05-2026_ADA.xlsx
rehost: yes
---

# Energy Commission 2024 Power Content Labels sortable table (web)

## Citation

California Energy Commission. "2024 PCL and Retail Sales Data" (2024 Power Content Labels sortable table, updated 2026-01-05). https://www.energy.ca.gov/sites/default/files/2026-01/2024_Power_Content_Labels_Sortable_Table_updated_01-05-2026_ADA.xlsx. Read 2026-12-19. Copy: `raw/web/2026-12-19 Energy Commission 2024 Power Content Labels sortable table.xlsx`, with a Markdown copy beside it.

## Bottom line

- The workbook lists California retail electricity portfolios. Each row gives 2024 retail sales in megawatt hours (MWh), greenhouse gas emissions intensity in pounds of carbon dioxide equivalent for each megawatt hour (lbs CO2e/MWh), and the share of each energy source.
- The state average for 2024 is 358.997245 lbs CO2e/MWh. Its retail sales are 2.336194e+08 MWh.
- The file has 162 portfolios. Their intensity runs from 0 to 1101.807276 lbs CO2e/MWh.
- By type, the file has 14 IOU rows, 66 POU rows, 64 CCA rows, 13 ESP rows, 4 Rural Electric Co-op rows and 1 Other row.

## Background

The California Energy Commission publishes a Power Content Label for each retail electricity portfolio that a supplier offers in the state. This workbook puts the 2024 labels in one table, with the retail sales of each portfolio. The sheet says "Current as of 01/05/2026".

The file labels each row with a supplier type: IOU, POU, CCA, ESP, Rural Electric Co-op or Other. It does not define these codes.

## Key claims

- The columns are "Retail Supplier Type", "Retail Supplier - Electricity Portfolio", "Retail Sales1 (MWh)" and "PCL GHG Emissions Intensity (lbs CO2e/MWh)", then the share of each source. (sheet 2024 PCL and Retail Sales Data, header row)
- State average: "| NaN | 2024 CA Utility Average4 | 2.336194e+08 | 358.997245 |". (sheet 2024 PCL and Retail Sales Data, first row)
- Note 4 defines it: "The state utility average greenhouse gas emissions intensity factor = the sum of all reported greenhouse gas emissions from individual retail portfolios (excluding grandfathered emissions) ÷ total retail sales." (Notes)
- Pacific Gas and Electric Company, base plan: "| IOU | Pacific Gas and Electric Company - Base Plan | 2.672297e+07 | 16.343371 |". Nuclear is 0.627998 of its mix. (sheet 2024 PCL and Retail Sales Data)
- Southern California Edison, default rate: "| IOU | Southern California Edison Company - SCE Default Rate | 5.039974e+07 | 514.941670 |". (sheet 2024 PCL and Retail Sales Data)
- San Diego Gas & Electric: "| IOU | SAN DIEGO GAS & ELECTRIC COMPANY - 2024 SDG&E Power Mix | 3.207210e+06 | 663.317362 |". (sheet 2024 PCL and Retail Sales Data)
- Los Angeles Department of Water and Power: "| POU | Los Angeles Department of Water and Power - LADWP Power Mix | 2.120703e+07 | 505.475726 |". (sheet 2024 PCL and Retail Sales Data)
- Sacramento Municipal Utility District: "| POU | Sacramento Municipal Utility District - SMUD General Mix | 9.892689e+06 | 356.282805 |". (sheet 2024 PCL and Retail Sales Data)
- Riverside Public Utilities: "| POU | City of Riverside, Riverside Public Utilities - RPU General Power Mix | 2.109675e+06 | 763.471791 |". (sheet 2024 PCL and Retail Sales Data)
- Pasadena: "| POU | City of Pasadena - PWP Power Mix | 9.499698e+05 | 535.260626 |". (sheet 2024 PCL and Retail Sales Data)
- Silicon Valley Power, non-residential: "| POU | City of Santa Clara dba Silicon Valley Power - Silicon Valley Power-Non-Residential | 4.385137e+06 | 483.172652 |". (sheet 2024 PCL and Retail Sales Data)
- San Diego Community Power, PowerOn: "| CCA | San Diego Community Power - PowerOn | 7.147247e+06 | 440.915540 |". (sheet 2024 PCL and Retail Sales Data)
- Note 3 defines unspecified power: "Unspecified power is electricity that has been purchased through open market transactions and is not traceable to a specific generation source under an auditable contract trail." (Notes)

## Evidence and method

This is a government dataset in an Excel workbook, with one sheet of data and a list of notes. Note 1 says retail sales "do not include self-consumption by a retail supplier or electricity produced for onsite consumption that was not sold to a customer by the retail supplier." Note 2 says the eligible renewable shares "do not reflect compliance with the Renewables Portfolio Standard (RPS), which uses a different methodology." The Markdown copy converts the sheet. Read the Excel original for exact cell values.

## Limits

- The file gives one figure for each portfolio for the year 2024. It gives no hourly, monthly or location-based figure.
- It does not say which portfolio serves a campus, a laboratory or a data center. A supplier can have more than one portfolio, and the file gives no customer count for each.
- Note 4 gives the formula of the state average. The file gives no formula for the intensity of a portfolio.
- Intensity is 0 for 51 portfolios. Note 4 excludes "grandfathered emissions" from the state average, and the file does not define them.
- One row disagrees with itself: "| CCA | Central Coast Community Energy - 3Cchoice | 4.634199e+06 | 416.840034 | 0.000000 | 0.021975 | 0.118223 | 0.009296 | 0.359644 | 0.048439 |". The eligible renewables subtotal reads 0.000000. The five eligible sources next to it sum to about 0.5576. This page does not say which cell is right.
- The file does not define its supplier type codes.
