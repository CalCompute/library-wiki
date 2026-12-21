---
title: EPA FRS facility record NASA Ames Moffett Field (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, location, federal-laboratory, california, nasa-ames]
elements: [A]
origin: web
tier: primary
citable: yes
url: https://frs-public.epa.gov/ords/frs_public2/frs_rest_services.get_facilities?output=JSON&registry_id=110000495759
rehost: yes
---

# EPA FRS facility record NASA Ames Moffett Field (web)

## Citation

U.S. Environmental Protection Agency (EPA), Facility Registry Service (FRS). Facility record, registry ID 110000495759, "NATIONAL AERONAUTICS & SPACE ADMINIST AMES RESEARCH CENTER". JSON, from the FRS public web service. https://frs-public.epa.gov/ords/frs_public2/frs_rest_services.get_facilities?output=JSON&registry_id=110000495759. Read 2026-12-19. Copy: [`raw/web/2026-12-19 EPA FRS facility record NASA Ames Moffett Field.md`](../../raw/web/2026-12-19%20EPA%20FRS%20facility%20record%20NASA%20Ames%20Moffett%20Field.md) (original: `.json` beside it).

## Bottom line

- The record places the facility "NATIONAL AERONAUTICS & SPACE ADMINIST AMES RESEARCH CENTER" at "MOFFETT FIELD", "MOUNTAIN VIEW", in the county "SANTA CLARA", California.
- It gives the latitude "37.41904" and the longitude "-122.05903".
- Its FIPS code is "06085". The JPL record in this library gives a FIPS code of the form "CA037".

## Background

EPA publishes facility records in the FRS. Its public web service returns one record in JSON for one registry ID. The record is a work of the U.S. Government, so the library rehosts it. The library uses this record for the place of the NASA Ames Research Center at Moffett Field. The record is short: its Markdown copy has 31 words, so `bin/grab.py` refused it, and it entered by hand.

## Key claims

- "FacilityName":"NATIONAL AERONAUTICS & SPACE ADMINIST AMES RESEARCH CENTER" (FRSFacility)
- "LocationAddress":"MOFFETT FIELD", "SupplementalLocation":"MAIL STOP 218-1", "CityName":"MOUNTAIN VIEW", "CountyName":"SANTA CLARA", "StateAbbr":"CA", "ZipCode":"94035" (FRSFacility)
- "FIPSCode":"06085" (FRSFacility)
- "Latitude83":"37.41904", "Longitude83":"-122.05903" (FRSFacility)

## Evidence and method

A federal registry record with 11 fields: registry ID, facility name, address, supplemental location, city, county, state, ZIP code, FIPS code, latitude and longitude. The latitude and longitude are decimal degrees. The field names end in "83". The "SupplementalLocation" field holds "MAIL STOP 218-1".

## Limits

- The record gives one point for the facility. It does not give the edge of the site.
- The record does not say how EPA got the point, and it does not describe the work of the center.
- The "FacilityName" value ends in "ADMINIST", and the "LocationAddress" value has no street number. The record does not say why.
- The "FIPSCode" value "06085" is a five-digit number. The JPL record gives "CA037". The record does not say what the code means. This page reports the values as they are and does not explain the difference.
- The FRS can hold other records under the same name or address, with other points. This page reports only registry ID 110000495759.
