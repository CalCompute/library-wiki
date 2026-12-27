---
title: DataSF Supplier Contracts API response for five payees of cloud providers and resellers (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [B, F, dataset, contracts, procurement, city-and-county-of-san-francisco, supplier-contracts]
elements: [B, F]
origin: web
tier: primary
citable: yes, attributed
url: https://data.sf.gov/resource/cqi5-hm2d.json?%24select=contract_no%2Ccontract_title%2Cterm_start_date%2Cterm_end_date%2Ccontract_type%2Cpurchasing_authority%2Csole_source_flg%2Cdepartment%2Cprime_contractor%2Cscope_of_work%2Cagreed_amt%2Cconsumed_amt%2Cpmt_amt%2Cdata_as_of&%24where=project_team_constituent%3D%27Prime+Contractor%27+AND+%28upper%28prime_contractor%29+like+%27INSIGHT%25%27+OR+upper%28prime_contractor%29+like+%27INTERVISION%25%27+OR+upper%28prime_contractor%29+like+%27MYTHICS%25%27+OR+upper%28prime_contractor%29+like+%27CARAHSOFT%25%27+OR+upper%28prime_contractor%29+like+%27ORACLE%25%27%29&%24limit=5000&%24order=prime_contractor%2Cterm_start_date%2Ccontract_no
rehost: yes
---

# DataSF Supplier Contracts API response for five payees of cloud providers and resellers (web)

## Citation

City and County of San Francisco, Office of the Controller (DataSF). "DataSF Supplier Contracts API response for five payees of cloud providers and resellers." JSON array returned by the open data portal at data.sf.gov, dataset `cqi5-hm2d` (Supplier Contracts), with `data_as_of` 2026-12-20. Fetched 2026-12-24. https://data.sf.gov/resource/cqi5-hm2d.json?%24select=contract_no%2Ccontract_title%2Cterm_start_date%2Cterm_end_date%2Ccontract_type%2Cpurchasing_authority%2Csole_source_flg%2Cdepartment%2Cprime_contractor%2Cscope_of_work%2Cagreed_amt%2Cconsumed_amt%2Cpmt_amt%2Cdata_as_of&%24where=project_team_constituent%3D%27Prime+Contractor%27+AND+%28upper%28prime_contractor%29+like+%27INSIGHT%25%27+OR+upper%28prime_contractor%29+like+%27INTERVISION%25%27+OR+upper%28prime_contractor%29+like+%27MYTHICS%25%27+OR+upper%28prime_contractor%29+like+%27CARAHSOFT%25%27+OR+upper%28prime_contractor%29+like+%27ORACLE%25%27%29&%24limit=5000&%24order=prime_contractor%2Cterm_start_date%2Ccontract_no. Read 2026-12-24. Original and Markdown copy: [`raw/web/2026-12-24 DataSF Supplier Contracts API response for five payees of cloud providers and resellers.json`](../../raw/web/DataSF%20Supplier%20Contracts%20API%20response%20for%20five%20payees%20of%20cloud%20providers%20and%20resellers.json), `raw/web/2026-12-24 DataSF Supplier Contracts API response for five payees of cloud providers and resellers.md`.

## Bottom line

- The response has 61 contracts in which one of five payee groups is the prime contractor: Carahsoft, Insight Public Sector, Intervision, Mythics and Oracle America. The `agreed_amt` values sum to $544,929,962.95. The `pmt_amt` values sum to $316,785,606.24.
- Each payee group, by contracts and `agreed_amt`:
  - CARAHSOFT TECHNOLOGY CORP: 13 contracts; agreed $64,507,763.44; paid $38,855,603.50.
  - INSIGHT PUBLIC SECTOR INC: 13 contracts; agreed $116,215,649.43; paid $81,336,322.85.
  - Intervision Systems LLC: 9 contracts; agreed $165,150,227.88; paid $99,629,777.74.
  - INTERVISION SYSTEMS TECHNOLOGIES INC: 2 contracts; agreed $10,546,751.00; paid $6,043,157.87.
  - MYTHICS, LLC dba MYTHICS VIII, LLC: 13 contracts; agreed $110,917,765.17; paid $60,902,696.58.
  - ORACLE AMERICA INC: 11 contracts; agreed $77,591,806.03; paid $30,018,047.70.
- The largest contract by payment is "Citywide Oracle Lic & Support", Mythics, term 2021-05-01 to 2028-11-30: `agreed_amt` $94,587,831, `pmt_amt` $48,684,976.68. The second is "TC91115 Juniper Offerings", Intervision: $74,040,000 and $47,414,112.23.

## Background

The file is the answer to one query on the City's open data portal, not a published report. [DataSF Supplier Contracts data set page (web)](DataSF%20Supplier%20Contracts%20data%20set%20page%20%28web%29.md) describes the data set. The query keeps contracts whose `project_team_constituent` is "Prime Contractor" and whose prime contractor name starts with INSIGHT, INTERVISION, MYTHICS, CARAHSOFT or ORACLE. It sorts by prime contractor, term start date and contract number, with a limit of 5,000 rows. The response has 61 rows, so the limit did not cut it. Each row has the fields `contract_no`, `contract_title`, `term_start_date`, `term_end_date`, `contract_type`, `purchasing_authority`, `sole_source_flg` (on 10 rows), `department`, `prime_contractor`, `scope_of_work`, `agreed_amt`, `consumed_amt`, `pmt_amt` and `data_as_of`.

## Key claims

The quotes are field names and cell values from the file. Sums are the sum of the field values.

- Largest by payment: `"contract_title": "Citywide Oracle Lic & Support"`, `"prime_contractor": "MYTHICS, LLC dba MYTHICS VIII, LLC"`, `"agreed_amt": "94587831"`, `"consumed_amt": "13251510.9"`, `"pmt_amt": "48684976.68"`.
- Cloud contracts: `"contract_title": "Citywide AWS Cloud Services"` (Intervision Systems LLC, term 2024-10-01 to 2030-09-30, `"agreed_amt": "6000000"`, `"pmt_amt": "1486581.96"`) and `"contract_title": "AIR50396 AWS Subscription"` (Intervision Systems LLC, term 2024-12-01 to 2028-11-30, `"agreed_amt": "9000000"`, `"pmt_amt": "2382252.6"`).
- Software: `"contract_title": "Citywide ServiceNow Products"` (Carahsoft, `"agreed_amt": "28300000"`, `"pmt_amt": "16863352.73"`, `"sole_source_flg": "X"`).
- Marketplace contracts: `"contract_title": "Tech Mktplc 2.0 Tier 1"` (Intervision and Insight, term 2019-01-01 to 2023-12-31) and `"contract_title": "Tech Marketplace 3.0_$20 mil"` (Insight, term 2024-01-01 to 2028-12-31, `"agreed_amt": "50248000"`).
- One contract title names AI: `"contract_title": "DT-FY26 Enterprise AI Summit"` (Intervision Systems LLC, `"agreed_amt": "6001"`, `"pmt_amt": "6000"`, term 2026-04-06 to 2026-06-30, contract type "Non-Purchasing Contract (Rents, etc.)").
- Of the 61 contracts, 36 have a `term_end_date` before 2026-12-20 (the `data_as_of` date) and 25 end on or after it. 10 carry `"sole_source_flg": "X"`.

## Evidence and method

- A government open data record, one row for each contract. The three amount fields come from the City's database: the contract amount (`agreed_amt`), `consumed_amt` and the amount paid (`pmt_amt`). The response does not define `consumed_amt`.
- The total paid is $316,785,606.24; the `consumed_amt` values sum to $38,214,322.91. Several large contracts have `consumed_amt` of 0 and a large `pmt_amt`, such as "Tech Mktplc 2.0 Tier 1" (Intervision, `"consumed_amt": "0"`, `"pmt_amt": "31440441.79"`).
- The contracts are the ones behind the payees in [DataSF vendor payments API response for cloud providers and resellers FY 2024-25 (web)](DataSF%20vendor%20payments%20API%20response%20for%20cloud%20providers%20and%20resellers%20FY%202024-25%20%28web%29.md).

## Limits

- The data set page says that direct purchase orders and direct vouchers are not contracts in this data set. A payment outside a contract is not here.
- `pmt_amt` is a total over the life of a contract, not a fiscal year. A one-year payment file does not match it.
- The response does not say what `consumed_amt` measures. Where it is 0 and `pmt_amt` is not 0, the response does not say how the two fields relate.
- Most contract titles are product names or contract codes. Few say what service the City buys, and none names a GPU, an AI compute service or a data centre.
- The query keeps five payee names only. Other resellers and cloud providers are not in the response.
