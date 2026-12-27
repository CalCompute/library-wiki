---
title: data.ca.gov organization list (web)
type: source
created: 2026-12-25
updated: 2026-12-25
source_count: 1
tags: [A, dataset, data-ca-gov, open-data, state-agencies, organizations]
elements: [A]
origin: web
tier: primary
citable: yes
url: https://data.ca.gov/api/3/action/organization_list?all_fields=true&include_dataset_count=true
rehost: yes
---

# data.ca.gov organization list (web)

## Citation

California Open Data Portal (data.ca.gov). Organization list with dataset counts, CKAN API response (`organization_list`, all fields). https://data.ca.gov/api/3/action/organization_list?all_fields=true&include_dataset_count=true. Copy: [`raw/web/2026-11-05 data.ca.gov organization list.md`](../../raw/web/2026-11-05%20data.ca.gov%20organization%20list.md) (original: `.json` beside it). Fetched 2026-11-05. Read 2026-12-25.

## Bottom line

- The response lists 62 organizations that publish data sets on the California Open Data Portal. The counts add up to 4,744 data sets.
- The California Department of Fish and Wildlife leads with 2,433 data sets. The California Department of Water Resources has 489 and the California Energy Commission has 213.
- The California Department of Technology has 18 and the California Department of Social Services has 12.

## Background

The portal runs on the CKAN open data platform. The API call returns one record for each organization with its name, description, image and data set count. The library's Markdown copy shows the counts as a table of organization, portal name and count.

## Key claims

- "data.ca.gov publishers by number of data sets, 62 organizations" (heading of the Markdown copy)
- "| 2433 | California Department of Fish and Wildlife | california-department-of-fish-and-wildlife |" (first table row)
- "| 18 | California Department of Technology | california-department-of-technology |" (table row)
- "| 0 | FI$Cal | fiscal |" (last table row)

## Evidence and method

An API response as of the fetch date. The sum of 4,744 is the sum of the 62 counts.

## Limits

- The counts change as agencies publish. They are a snapshot of Nov. 5, 2026.
- A data set count does not say how large or how useful a data set is.
- It does not list which data sets are for compute or AI use.
