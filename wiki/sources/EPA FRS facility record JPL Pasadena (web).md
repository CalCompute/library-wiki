---
title: EPA FRS facility record JPL Pasadena (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, location, federal-laboratory, california, jpl]
elements: [A]
origin: web
tier: primary
citable: yes
url: https://frs-public.epa.gov/ords/frs_public2/frs_rest_services.get_facilities?output=JSON&registry_id=110002626061
rehost: yes
---

# EPA FRS facility record JPL Pasadena (web)

## Citation

U.S. Environmental Protection Agency (EPA), Facility Registry Service (FRS). Facility record, registry ID 110002626061, "NASA JET PROPULSION LAB". JSON, from the FRS public web service. https://frs-public.epa.gov/ords/frs_public2/frs_rest_services.get_facilities?output=JSON&registry_id=110002626061. Read 2026-12-19. Copy: [`raw/web/2026-12-19 EPA FRS facility record JPL Pasadena.md`](../../raw/web/2026-12-19%20EPA%20FRS%20facility%20record%20JPL%20Pasadena.md) (original: `.json` beside it).

## Bottom line

- The record places the facility "NASA JET PROPULSION LAB" at "4800 OAK GROVE DRIVE", "PASADENA", in the county "LOS ANGELES", California.
- It gives the latitude "34.184546" and the longitude "-118.17153".
- Its FIPS code is "CA037". The NASA Ames record in this library gives a FIPS code of the form "06085".

## Background

EPA publishes facility records in the FRS. Its public web service returns one record in JSON for one registry ID. The record is a work of the U.S. Government, so the library rehosts it. The library uses this record for the place of the Jet Propulsion Laboratory (JPL) in Pasadena. The record is short: its Markdown copy has 26 words, so `bin/grab.py` refused it, and it entered by hand.

## Key claims

- "FacilityName":"NASA JET PROPULSION LAB" (FRSFacility)
- "LocationAddress":"4800 OAK GROVE DRIVE", "CityName":"PASADENA", "CountyName":"LOS ANGELES", "StateAbbr":"CA", "ZipCode":"91109" (FRSFacility)
- "FIPSCode":"CA037" (FRSFacility)
- "Latitude83":"34.184546", "Longitude83":"-118.17153" (FRSFacility)

## Evidence and method

A federal registry record with 11 fields: registry ID, facility name, address, supplemental location, city, county, state, ZIP code, FIPS code, latitude and longitude. The latitude and longitude are decimal degrees. The field names end in "83". The "SupplementalLocation" field is null.

## Limits

- The record gives one point for the facility. It does not give the edge of the site.
- The record does not say how EPA got the point, and it does not describe the work of the laboratory.
- The facility name is "NASA JET PROPULSION LAB". The record does not name the operator.
- The "FIPSCode" value "CA037" has the state letters and a three-digit county code. The record does not say what the code means. The NASA Ames record gives "06085". This page reports the values as they are and does not explain the difference.
- The FRS can hold other records under the same name or address, with other points. This page reports only registry ID 110002626061.
