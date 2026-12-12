---
title: QCEW 2025 annual area file 06999 Unknown Or Undefined California (web)
type: source
created: 2026-12-07
updated: 2026-12-07
source_count: 1
tags: [A, E, bls, qcew, employment-data, wages, california, data-sources]
elements: [A, E]
origin: web
tier: primary
citable: yes
url: https://data.bls.gov/cew/data/api/2025/a/area/06999.csv
rehost: yes
---

# QCEW 2025 annual area file 06999 Unknown Or Undefined California (web)

## Citation

U.S. Bureau of Labor Statistics (BLS), Quarterly Census of Employment and Wages (QCEW). Annual average area file for 2025, area 06999 (Unknown Or Undefined, California). CSV data file, 2,376 rows, publication date not stated. https://data.bls.gov/cew/data/api/2025/a/area/06999.csv. Copy: [`raw/web/2026-12-07 QCEW 2025 annual area file 06999 Unknown Or Undefined California.md`](../../raw/web/2026-12-07%20QCEW%202025%20annual%20area%20file%2006999%20Unknown%20Or%20Undefined%20California.md) (original: `.csv` beside it). Fetched 2026-12-07. Read 2026-12-07.

## Bottom line

- The file gives 2025 annual QCEW counts for California worksites that have no defined physical location. In total, it has 74,041 establishments, an average of 591,166 jobs and $92,840,589,065 in wages.
- Most of it is in ownership code 5: 73,783 establishments and 578,972 jobs. Industry code 518210 has 1,364 establishments and 14,421 jobs, with an average annual pay of $147,853.

## Background

QCEW counts the employment and wages that employers report to state unemployment insurance (UI) programs ([BLS QCEW overview (web)](BLS%20QCEW%20overview%20%28web%29.md)). The code "999" after a state code marks worksites "that do not have a physical location defined with an address" ([BLS QCEW area code guide (web)](BLS%20QCEW%20area%20code%20guide%20%28web%29.md)). A state uses "unknown" when it "is unable to identify the physical location of an establishment" ([BLS Handbook of Methods QCEW calculation (web)](BLS%20Handbook%20of%20Methods%20QCEW%20calculation%20%28web%29.md)). The file has one row for each ownership and industry code, with levels, location quotients and changes from 2024.

## Key claims

- Area "06999", ownership "0", industry "10", year "2025", quarter "A": annual average establishments "74041", annual average employment "591166", total annual wages "92840589065", average annual pay "157047". (row 1)
- Same row, change over the year: employment "30144" ("5.4" percent), average annual pay "20174" ("14.7" percent). (row 1, oty columns)
- Ownership "1", industry "10": establishments "170", employment "9710". Ownership "2": "13" and "493". Ownership "3": "75" and "1991". (rows of industry code 10)
- Ownership "5", industry "10": establishments "73783", employment "578972", average annual pay "158058". (row of industry code 10)
- Ownership "5", industry "518210": establishments "1364", employment "14421", average annual pay "147853", employment change "585" ("4.2" percent). (row of industry code 518210)
- Ownership "5", industry "541511": establishments "5321", employment "21994"; industry "541512": "3566" and "18689". (rows of industry codes 541511 and 541512)
- The disclosure code "N" marks 686 of the 2,376 rows. These rows give an establishment count, and "0" for employment and wages. (column disclosure_code)

## Evidence and method

This is a federal statistical data file of counts, not estimates, built from UI reports ([BLS Handbook of Methods QCEW calculation (web)](BLS%20Handbook%20of%20Methods%20QCEW%20calculation%20%28web%29.md)). It has one annual row for each ownership and industry code, with size code "0". The file does not define the code "N". BLS withholds data "when necessary to protect the identity of employers" ([BLS Handbook of Methods QCEW calculation (web)](BLS%20Handbook%20of%20Methods%20QCEW%20calculation%20%28web%29.md)).

## Limits

- The file gives codes only. It has no titles for the ownership codes, the industry codes or the aggregation levels. This page gives no titles, because no source in this library states them.
- The jobs in this file have no county. The file cannot show where in California the work takes place.
- A state can later give a county to an establishment with an "unknown" location ([BLS Handbook of Methods QCEW calculation (web)](BLS%20Handbook%20of%20Methods%20QCEW%20calculation%20%28web%29.md)). The size of this area can thus change from year to year for that reason.
- The file has no figures for California as a whole. It does not say what share of California jobs it holds.
