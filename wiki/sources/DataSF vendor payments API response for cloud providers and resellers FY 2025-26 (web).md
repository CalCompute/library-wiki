---
title: DataSF vendor payments API response for cloud providers and resellers FY 2025-26 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, B, dataset, cloud-spending, reseller, city-and-county-of-san-francisco, vendor-payments]
elements: [A, B]
origin: web
tier: primary
citable: yes, attributed
url: https://data.sf.gov/resource/n9pm-xkyq.json?%24select=vendor%2C+department%2C+character%2C+object%2C+sub_object%2C+contract_title%2C+sum%28vouchers_paid%29+as+amount%2C+count%28%2A%29+as+lines&%24where=fiscal_year%3D%272026%27+AND+%28upper%28vendor%29+like+%27AMAZON+WEB+SERVICES%25%27+OR+upper%28vendor%29+like+%27MICROSOFT%25%27+OR+upper%28vendor%29+like+%27GOOGLE%25%27+OR+upper%28vendor%29+like+%27ORACLE%25%27+OR+upper%28vendor%29+like+%27SALESFORCE%25%27+OR+upper%28vendor%29+like+%27SNOWFLAKE%25%27+OR+upper%28vendor%29+like+%27OPENAI%25%27+OR+upper%28vendor%29+like+%27OPEN+AI%25%27+OR+upper%28vendor%29+like+%27ANTHROPIC%25%27+OR+upper%28vendor%29+like+%27OROCK%25%27+OR+upper%28vendor%29+like+%27CARAHSOFT%25%27+OR+upper%28vendor%29+like+%27SHI+INTERNATIONAL%25%27+OR+upper%28vendor%29+like+%27CDW%25%27+OR+upper%28vendor%29+like+%27DELL%25%27+OR+upper%28vendor%29+like+%27RACKSPACE%25%27+OR+upper%28vendor%29+like+%27INTERVISION%25%27+OR+upper%28vendor%29+like+%27MYTHICS%25%27+OR+upper%28vendor%29+like+%27CRAYON%25%27+OR+upper%28vendor%29+like+%27INSIGHT+PUBLIC%25%27+OR+upper%28vendor%29+like+%27INSIGHT+DIRECT%25%27%29&%24limit=50000&%24group=vendor%2C+department%2C+character%2C+object%2C+sub_object%2C+contract_title&%24order=vendor%2C+department%2C+character%2C+object%2C+sub_object%2C+contract_title
rehost: yes
---

# DataSF vendor payments API response for cloud providers and resellers FY 2025-26 (web)

## Citation

City and County of San Francisco, Office of the Controller. "DataSF vendor payments API response for cloud providers and resellers FY 2025-26." JSON array returned by the open data portal at data.sf.gov, dataset `n9pm-xkyq`, for `fiscal_year` '2026'. Fetched 2026-12-22. https://data.sf.gov/resource/n9pm-xkyq.json?%24select=vendor%2C+department%2C+character%2C+object%2C+sub_object%2C+contract_title%2C+sum%28vouchers_paid%29+as+amount%2C+count%28%2A%29+as+lines&%24where=fiscal_year%3D%272026%27+AND+%28upper%28vendor%29+like+%27AMAZON+WEB+SERVICES%25%27+OR+upper%28vendor%29+like+%27MICROSOFT%25%27+OR+upper%28vendor%29+like+%27GOOGLE%25%27+OR+upper%28vendor%29+like+%27ORACLE%25%27+OR+upper%28vendor%29+like+%27SALESFORCE%25%27+OR+upper%28vendor%29+like+%27SNOWFLAKE%25%27+OR+upper%28vendor%29+like+%27OPENAI%25%27+OR+upper%28vendor%29+like+%27OPEN+AI%25%27+OR+upper%28vendor%29+like+%27ANTHROPIC%25%27+OR+upper%28vendor%29+like+%27OROCK%25%27+OR+upper%28vendor%29+like+%27CARAHSOFT%25%27+OR+upper%28vendor%29+like+%27SHI+INTERNATIONAL%25%27+OR+upper%28vendor%29+like+%27CDW%25%27+OR+upper%28vendor%29+like+%27DELL%25%27+OR+upper%28vendor%29+like+%27RACKSPACE%25%27+OR+upper%28vendor%29+like+%27INTERVISION%25%27+OR+upper%28vendor%29+like+%27MYTHICS%25%27+OR+upper%28vendor%29+like+%27CRAYON%25%27+OR+upper%28vendor%29+like+%27INSIGHT+PUBLIC%25%27+OR+upper%28vendor%29+like+%27INSIGHT+DIRECT%25%27%29&%24limit=50000&%24group=vendor%2C+department%2C+character%2C+object%2C+sub_object%2C+contract_title&%24order=vendor%2C+department%2C+character%2C+object%2C+sub_object%2C+contract_title. Copy: [`raw/web/2026-12-22 DataSF vendor payments API response for cloud providers and resellers FY 2025-26.json`](../../raw/web/2026-12-22%20DataSF%20vendor%20payments%20API%20response%20for%20cloud%20providers%20and%20resellers%20FY%202025-26.json) (Markdown copy beside it). Read 2026-12-24.

## Bottom line

- The response has 273 grouped rows. They sum to $54,163,773.40 over 1,106 payment lines, in 45 departments.
- Four vendor groups lead: INSIGHT PUBLIC SECTOR INC $12,842,765.58, MYTHICS LLC dba MYTHICS VIII LLC $11,461,927.99, CDW GOVERNMENT LLC $9,906,638.86, Intervision Systems LLC $8,897,787.78. Insight Public Sector holds 23.7% of the sum.
- Rows that name a cloud or data platform contract: "SFMTA-2024-37 - MS EA" $3,425,278.97; "Citywide MS Unified Support" $1,866,934.86; "AIR50396 AWS Subscription" $924,744.54.

## Background

The file is the answer to one query on the City's open data portal, not a published report. The query keeps payments whose vendor name starts with one of 20 names. The first ten names are: Amazon Web Services, Microsoft, Google, Oracle, Salesforce, Snowflake, OpenAI, Open AI, Anthropic, Orock. The next ten are: Carahsoft, SHI International, CDW, Dell, Rackspace, InterVision, Mythics, Crayon, Insight Public Sector, Insight Direct. It sums `vouchers_paid` and counts lines for each group of vendor, department, character, object, sub-object and contract title.

## Key claims

The quotes are field names and cell values from the file. Sums are the sum of the `amount` values.

- Largest row by amount (item 194): "vendor": "INSIGHT PUBLIC SECTOR INC", "department": "MTA Municipal Transprtn Agncy", "object": "Other Current Expenses", "sub_object": "Software Licensing Fees", "contract_title": "SFMTA-2024-37 - MS EA", "amount": "3425278.97", "lines": "16".
- Rows with `contract_title` "SFMTA-2024-37 - MS EA" and vendor "INSIGHT PUBLIC SECTOR INC" sum to $3,425,278.97 over 16 lines, in "MTA Municipal Transprtn Agncy".
- Rows with `contract_title` "Citywide MS Unified Support" and vendor "MICROSOFT CORP" sum to $1,866,934.86 over 3 lines, in "DT  GSA - Technology".
- Rows with `contract_title` "AIR50396 AWS Subscription" and vendor "Intervision Systems LLC" sum to $924,744.54 over 7 lines, in "AIR Airport Commission".
- Rows with `contract_title` "Citywide AWS Cloud Services" and vendor "Intervision Systems LLC" sum to $702,343.64 over 28 lines, in "DT  GSA - Technology".
- Rows with `contract_title` "DT- Snowflake Enterprise Agmt" and vendor "SNOWFLAKE INC" sum to $597,000.00 over 3 lines, in "DT  GSA - Technology"; "PUC Public Utilities Commsn".
- Vendor groups with the largest sums. Each group adds all spellings of one name:
  - INSIGHT PUBLIC SECTOR INC: $12,842,765.58, 246 lines
  - MYTHICS LLC dba MYTHICS VIII LLC: $11,461,927.99, 253 lines
  - CDW GOVERNMENT LLC: $9,906,638.86, 321 lines
  - Intervision Systems LLC: $8,897,787.78, 141 lines
  - CARAHSOFT TECHNOLOGY CORP: $7,159,647.77, 94 lines
  - MICROSOFT CORP: $1,866,934.86, 3 lines
- Departments with the largest sums: "DT  GSA - Technology" $12,641,469.21; "AIR Airport Commission" $7,864,676.47; "MTA Municipal Transprtn Agncy" $7,219,771.77; "PUC Public Utilities Commsn" $6,757,695.45.

## Evidence and method

- A city payment ledger, grouped by a query. The response has 273 rows and 12 spellings of vendor names.
- The sums above add every row, including spelling variants of one vendor name.
- The response has no payment description, so a row does not say what the City bought.
- Query names with no row in this response: Amazon Web Services, Google, OpenAI, Open AI, Anthropic. Also none for: Orock, SHI International, Rackspace, Crayon, Insight Direct.

## Limits

- The response is not the City's total spending on cloud services. It holds only the 20 vendor-name prefixes of the query.
- A payment to a vendor does not name the cloud provider behind it, unless a field says so. The `contract_title` is blank on 61 rows.
- The response does not say if the payments for the year are complete.
- It has 21 rows with a zero amount. It has no row with a negative amount.
- It shows no purchase of GPU time and no AI service by name.
- It says nothing about CalCompute.

## Related pages

- [CDT TA 22-04 off-premises cloud service offering changes (web)](CDT%20TA%2022-04%20off-premises%20cloud%20service%20offering%20changes%20%28web%29.md) lists vendors that share names with rows here, such as Dell and Mythics. The response does not link a row to it.
- [CDT agreement 20-14310 InterVision Google Cloud FedRAMP Moderate (web)](CDT%20agreement%2020-14310%20InterVision%20Google%20Cloud%20FedRAMP%20Moderate%20%28web%29.md) is a state agreement with a vendor of the same name as the "Intervision Systems LLC" rows. The response does not link a row to it.
