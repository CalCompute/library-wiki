---
title: EPA FRS facility record Sandia Livermore (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, location, national-laboratory, california, sandia]
elements: [A]
origin: web
tier: primary
citable: yes
url: https://frs-public.epa.gov/ords/frs_public2/frs_rest_services.get_facilities?output=JSON&registry_id=110000621471
rehost: yes
---

# EPA FRS facility record Sandia Livermore (web)

## Citation

U.S. Environmental Protection Agency (EPA), Facility Registry Service (FRS). Facility record, registry ID 110000621471, "SANDIA LAB". JSON, from the FRS public web service. https://frs-public.epa.gov/ords/frs_public2/frs_rest_services.get_facilities?output=JSON&registry_id=110000621471. Read 2026-12-19. Copy: [`raw/web/2026-12-19 EPA FRS facility record Sandia Livermore.md`](../../raw/web/2026-12-19%20EPA%20FRS%20facility%20record%20Sandia%20Livermore.md) (original: `.json` beside it).

## Bottom line

- The record places the facility "SANDIA LAB" at "7011 EAST AVENUE", "LIVERMORE", in the county "ALAMEDA", California.
- It gives the latitude "37.67978" and the longitude "-121.71074".

## Background

EPA publishes facility records in the FRS. Its public web service returns one record in JSON for one registry ID. The record is a work of the U.S. Government, so the library rehosts it. The library uses this record for the place of the Sandia laboratory in Livermore. The record is short: its Markdown copy has 22 words, so `bin/grab.py` refused it, and it entered by hand.

## Key claims

- "FacilityName":"SANDIA LAB" (FRSFacility)
- "LocationAddress":"7011 EAST AVENUE", "CityName":"LIVERMORE", "CountyName":"ALAMEDA", "StateAbbr":"CA", "ZipCode":"94550" (FRSFacility)
- "FIPSCode":"06001" (FRSFacility)
- "Latitude83":"37.67978", "Longitude83":"-121.71074" (FRSFacility)

## Evidence and method

A federal registry record with 11 fields: registry ID, facility name, address, supplemental location, city, county, state, ZIP code, FIPS code, latitude and longitude. The latitude and longitude are decimal degrees. The field names end in "83". The "SupplementalLocation" field is null.

## Limits

- The record gives one point for the facility. It does not give the edge of the site.
- The record does not say how EPA got the point, and it does not describe the work of the laboratory.
- The facility name is "SANDIA LAB". The record does not name the operator or the full name of the laboratory.
- The FRS can hold other records under the same name or address, with other points. This page reports only registry ID 110000621471.
