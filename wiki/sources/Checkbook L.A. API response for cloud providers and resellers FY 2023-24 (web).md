---
title: Checkbook L.A. API response for cloud providers and resellers FY 2023-24 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, B, dataset, cloud-spending, reseller, city-of-los-angeles, vendor-payments]
elements: [A, B]
origin: web
tier: primary
citable: yes, attributed
url: https://controllerdata.lacity.org/resource/pggv-e4fn.json?%24select=vendor_name%2C+department_name%2C+account_name%2C+case%28upper%28description%29+like+%27%25AZURE%25%27+OR+upper%28description%29+like+%27%25CLOUD%25%27+OR+upper%28description%29+like+%27%25HOSTING%25%27+OR+upper%28description%29+like+%27%25HOSTED%25%27+OR+upper%28description%29+like+%27%25SAAS%25%27+OR+upper%28description%29+like+%27%25IAAS%25%27+OR+upper%28description%29+like+%27%25PAAS%25%27+OR+upper%28description%29+like+%27%25VIRTUAL+MACHINE%25%27+OR+upper%28description%29+like+%27%25AMAZON+WEB%25%27+OR+upper%28description%29+like+%27AWS+%25%27+OR+upper%28description%29+like+%27%25+AWS+%25%27+OR+upper%28description%29+like+%27%25+AWS%27+OR+upper%28description%29+%3D+%27AWS%27+OR+upper%28description%29+like+%27GCP+%25%27+OR+upper%28description%29+like+%27%25+GCP+%25%27+OR+upper%28description%29+like+%27%25+GCP%27+OR+upper%28description%29+%3D+%27GCP%27%2C+%27cloud%27%2C+upper%28description%29+like+%27%25365%25%27+OR+upper%28description%29+like+%27%25OUTLOOK%25%27+OR+upper%28description%29+like+%27%25EXCHANGE%25%27+OR+upper%28description%29+like+%27%25WINDOWS%25%27+OR+upper%28description%29+like+%27%25LICENSE%25%27+OR+upper%28description%29+like+%27%25LICENCE%25%27+OR+upper%28description%29+like+%27%25SOFTWARE%25%27+OR+upper%28description%29+like+%27%25ENTERPRISE+AGREEMENT%25%27+OR+upper%28description%29+like+%27%25ADOBE%25%27+OR+upper%28description%29+like+%27%25DYNAMICS%25%27+OR+upper%28description%29+like+%27%25WORKSPACE%25%27+OR+upper%28description%29+like+%27%25ANALYTICS%25%27+OR+upper%28description%29+like+%27SQL+%25%27+OR+upper%28description%29+like+%27%25+SQL+%25%27+OR+upper%28description%29+like+%27%25+SQL%27+OR+upper%28description%29+%3D+%27SQL%27+OR+upper%28description%29+like+%27EA+%25%27+OR+upper%28description%29+like+%27%25+EA+%25%27+OR+upper%28description%29+like+%27%25+EA%27+OR+upper%28description%29+%3D+%27EA%27+OR+upper%28description%29+like+%27TEAMS+%25%27+OR+upper%28description%29+like+%27%25+TEAMS+%25%27+OR+upper%28description%29+like+%27%25+TEAMS%27+OR+upper%28description%29+%3D+%27TEAMS%27+OR+upper%28description%29+like+%27MAPS+%25%27+OR+upper%28description%29+like+%27%25+MAPS+%25%27+OR+upper%28description%29+like+%27%25+MAPS%27+OR+upper%28description%29+%3D+%27MAPS%27%2C+%27soft%27%2C+true%2C+%27none%27%29+as+dc%2C+sum%28dollar_amount%29+as+amount%2C+count%28%2A%29+as+lines&%24where=fiscal_year%3D%272024%27+AND+%28upper%28vendor_name%29+like+%27AMAZON+WEB+SERVICES%25%27+OR+upper%28vendor_name%29+like+%27MICROSOFT%25%27+OR+upper%28vendor_name%29+like+%27GOOGLE%25%27+OR+upper%28vendor_name%29+like+%27ORACLE%25%27+OR+upper%28vendor_name%29+like+%27SALESFORCE%25%27+OR+upper%28vendor_name%29+like+%27SNOWFLAKE%25%27+OR+upper%28vendor_name%29+like+%27OPENAI%25%27+OR+upper%28vendor_name%29+like+%27OPEN+AI%25%27+OR+upper%28vendor_name%29+like+%27ANTHROPIC%25%27+OR+upper%28vendor_name%29+like+%27OROCK%25%27+OR+upper%28vendor_name%29+like+%27CARAHSOFT%25%27+OR+upper%28vendor_name%29+like+%27SHI+INTERNATIONAL%25%27+OR+upper%28vendor_name%29+like+%27CDW%25%27+OR+upper%28vendor_name%29+like+%27DELL%25%27+OR+upper%28vendor_name%29+like+%27RACKSPACE%25%27+OR+upper%28vendor_name%29+like+%27INTERVISION%25%27+OR+upper%28vendor_name%29+like+%27MYTHICS%25%27+OR+upper%28vendor_name%29+like+%27CRAYON%25%27+OR+upper%28vendor_name%29+like+%27INSIGHT+PUBLIC%25%27+OR+upper%28vendor_name%29+like+%27INSIGHT+DIRECT%25%27%29&%24limit=50000&%24group=vendor_name%2C+department_name%2C+account_name%2C+dc&%24order=vendor_name%2C+department_name%2C+account_name%2C+dc
rehost: no
---

# Checkbook L.A. API response for cloud providers and resellers FY 2023-24 (web)

## Citation

City of Los Angeles, Office of the Controller. "Checkbook L.A. API response for cloud providers and resellers FY 2023-24." JSON array returned by the open data portal at controllerdata.lacity.org, dataset `pggv-e4fn`, for `fiscal_year` '2024'. Fetched 2026-12-22. https://controllerdata.lacity.org/resource/pggv-e4fn.json?%24select=vendor_name%2C+department_name%2C+account_name%2C+case%28upper%28description%29+like+%27%25AZURE%25%27+OR+upper%28description%29+like+%27%25CLOUD%25%27+OR+upper%28description%29+like+%27%25HOSTING%25%27+OR+upper%28description%29+like+%27%25HOSTED%25%27+OR+upper%28description%29+like+%27%25SAAS%25%27+OR+upper%28description%29+like+%27%25IAAS%25%27+OR+upper%28description%29+like+%27%25PAAS%25%27+OR+upper%28description%29+like+%27%25VIRTUAL+MACHINE%25%27+OR+upper%28description%29+like+%27%25AMAZON+WEB%25%27+OR+upper%28description%29+like+%27AWS+%25%27+OR+upper%28description%29+like+%27%25+AWS+%25%27+OR+upper%28description%29+like+%27%25+AWS%27+OR+upper%28description%29+%3D+%27AWS%27+OR+upper%28description%29+like+%27GCP+%25%27+OR+upper%28description%29+like+%27%25+GCP+%25%27+OR+upper%28description%29+like+%27%25+GCP%27+OR+upper%28description%29+%3D+%27GCP%27%2C+%27cloud%27%2C+upper%28description%29+like+%27%25365%25%27+OR+upper%28description%29+like+%27%25OUTLOOK%25%27+OR+upper%28description%29+like+%27%25EXCHANGE%25%27+OR+upper%28description%29+like+%27%25WINDOWS%25%27+OR+upper%28description%29+like+%27%25LICENSE%25%27+OR+upper%28description%29+like+%27%25LICENCE%25%27+OR+upper%28description%29+like+%27%25SOFTWARE%25%27+OR+upper%28description%29+like+%27%25ENTERPRISE+AGREEMENT%25%27+OR+upper%28description%29+like+%27%25ADOBE%25%27+OR+upper%28description%29+like+%27%25DYNAMICS%25%27+OR+upper%28description%29+like+%27%25WORKSPACE%25%27+OR+upper%28description%29+like+%27%25ANALYTICS%25%27+OR+upper%28description%29+like+%27SQL+%25%27+OR+upper%28description%29+like+%27%25+SQL+%25%27+OR+upper%28description%29+like+%27%25+SQL%27+OR+upper%28description%29+%3D+%27SQL%27+OR+upper%28description%29+like+%27EA+%25%27+OR+upper%28description%29+like+%27%25+EA+%25%27+OR+upper%28description%29+like+%27%25+EA%27+OR+upper%28description%29+%3D+%27EA%27+OR+upper%28description%29+like+%27TEAMS+%25%27+OR+upper%28description%29+like+%27%25+TEAMS+%25%27+OR+upper%28description%29+like+%27%25+TEAMS%27+OR+upper%28description%29+%3D+%27TEAMS%27+OR+upper%28description%29+like+%27MAPS+%25%27+OR+upper%28description%29+like+%27%25+MAPS+%25%27+OR+upper%28description%29+like+%27%25+MAPS%27+OR+upper%28description%29+%3D+%27MAPS%27%2C+%27soft%27%2C+true%2C+%27none%27%29+as+dc%2C+sum%28dollar_amount%29+as+amount%2C+count%28%2A%29+as+lines&%24where=fiscal_year%3D%272024%27+AND+%28upper%28vendor_name%29+like+%27AMAZON+WEB+SERVICES%25%27+OR+upper%28vendor_name%29+like+%27MICROSOFT%25%27+OR+upper%28vendor_name%29+like+%27GOOGLE%25%27+OR+upper%28vendor_name%29+like+%27ORACLE%25%27+OR+upper%28vendor_name%29+like+%27SALESFORCE%25%27+OR+upper%28vendor_name%29+like+%27SNOWFLAKE%25%27+OR+upper%28vendor_name%29+like+%27OPENAI%25%27+OR+upper%28vendor_name%29+like+%27OPEN+AI%25%27+OR+upper%28vendor_name%29+like+%27ANTHROPIC%25%27+OR+upper%28vendor_name%29+like+%27OROCK%25%27+OR+upper%28vendor_name%29+like+%27CARAHSOFT%25%27+OR+upper%28vendor_name%29+like+%27SHI+INTERNATIONAL%25%27+OR+upper%28vendor_name%29+like+%27CDW%25%27+OR+upper%28vendor_name%29+like+%27DELL%25%27+OR+upper%28vendor_name%29+like+%27RACKSPACE%25%27+OR+upper%28vendor_name%29+like+%27INTERVISION%25%27+OR+upper%28vendor_name%29+like+%27MYTHICS%25%27+OR+upper%28vendor_name%29+like+%27CRAYON%25%27+OR+upper%28vendor_name%29+like+%27INSIGHT+PUBLIC%25%27+OR+upper%28vendor_name%29+like+%27INSIGHT+DIRECT%25%27%29&%24limit=50000&%24group=vendor_name%2C+department_name%2C+account_name%2C+dc&%24order=vendor_name%2C+department_name%2C+account_name%2C+dc. Read 2026-12-24.

## Bottom line

- The response has 395 grouped rows. They sum to $88,488,478.86 over 6,562 payment lines, in 49 departments.
- Four vendor groups lead: INSIGHT PUBLIC SECTOR INC $56,211,325.38, ORACLE AMERICA INC $11,253,260.06, ORACLE CORPORATION $9,279,012.53, DELL MARKETING L P $8,098,546.47. Insight Public Sector holds 63.5% of the sum.
- The query labels each row with a `dc` class from keywords in the payment description. "cloud" rows sum to $3,755,974.86, "soft" rows to $15,471,986.10.

## Background

The file is the answer to one query on the City's open data portal, not a published report. The query keeps payments whose vendor name starts with one of 20 names. The first ten names are: Amazon Web Services, Microsoft, Google, Oracle, Salesforce, Snowflake, OpenAI, Open AI, Anthropic, Orock. The next ten are: Carahsoft, SHI International, CDW, Dell, Rackspace, InterVision, Mythics, Crayon, Insight Public Sector, Insight Direct. It sums `dollar_amount` and counts lines for each group of vendor, department, account and `dc`.

The `dc` class comes from the query, not from the City. It is "cloud" when the payment description holds a word such as AZURE, CLOUD, HOSTING, SAAS, IAAS, PAAS, AMAZON WEB, AWS or GCP. It is "soft" for words such as LICENSE, SOFTWARE, 365, WINDOWS or ENTERPRISE AGREEMENT. It is "none" for the rest.

## Key claims

The quotes are field names and cell values from the file. Sums are the sum of the `amount` values.

- Largest row by amount (item 221): "vendor_name": "INSIGHT PUBLIC SECTOR INC", "department_name": "INFORMATION TECHNOLOGY AGENCY", "account_name": "CONTRACTUAL SERVICES", "dc": "none", "amount": "10981243.03", "lines": "364".
- The `dc` value "cloud" is on 45 rows. They sum to $3,755,974.86 over 513 lines. Vendor groups: Insight Public Sector $3,387,719.01, Mythics $291,755.85, Oracle America $76,500.00.
- The `dc` value "soft" is on 71 rows ($15,471,986.10, 928 lines). The value "none" is on 279 rows ($69,260,517.90, 5,121 lines).
- Departments with the largest "cloud" sums: "NON-DEPARTMENTAL - APPROPRIATIONS TO SPECIAL PURPOSE FUND" $785,200.81; "POLICE" $653,651.34; "HARBOR" $529,983.32.
- The response has no row for "AMAZON WEB SERVICES", Microsoft or Google.
- Vendor groups with the largest sums. Each group adds all spellings of one name:
  - INSIGHT PUBLIC SECTOR INC: $56,211,325.38, 3,874 lines (2 spellings)
  - ORACLE AMERICA INC: $11,253,260.06, 795 lines (3 spellings)
  - ORACLE CORPORATION: $9,279,012.53, 52 lines
  - DELL MARKETING L P: $8,098,546.47, 1,685 lines (2 spellings)
  - CARAHSOFT TECHNOLOGY CORP: $2,820,336.93, 10 lines (3 spellings)
  - CDW GOVERNMENT INC: $524,733.58, 58 lines (2 spellings)
- Departments with the largest sums: "WATER AND POWER" $20,213,064.77; "POLICE" $15,745,581.25; "INFORMATION TECHNOLOGY AGENCY" $14,066,124.67; "NON-DEPARTMENTAL - APPROPRIATIONS TO SPECIAL PURPOSE FUND" $7,525,812.15.

## Evidence and method

- A city payment ledger, grouped by a query. The response has 395 rows and 16 spellings of vendor names.
- The sums above add every row, including spelling variants of one vendor name.
- The response has no payment description, so a row does not say what the City bought.
- Query names with no row in this response: Amazon Web Services, Microsoft, Google, Salesforce, Snowflake. Also none for: OpenAI, Open AI, Anthropic, Orock, Rackspace. Also none for: InterVision, Crayon, Insight Direct.

## Limits

- The response is not the City's total spending on cloud services. It holds only the 20 vendor-name prefixes of the query.
- A payment to a vendor does not name the cloud provider behind it, unless a field says so. The `dc` class is a keyword guess, so a "none" row can still be a cloud payment.
- The response does not say if the payments for the year are complete.
- It has 0 rows with a zero amount. It has no row with a negative amount.
- It shows no purchase of GPU time and no AI service by name.
- It says nothing about CalCompute.

## Related pages

- [CDT TA 22-04 off-premises cloud service offering changes (web)](CDT%20TA%2022-04%20off-premises%20cloud%20service%20offering%20changes%20%28web%29.md) lists vendors that share names with rows here, such as Dell and Mythics. The response does not link a row to it.
