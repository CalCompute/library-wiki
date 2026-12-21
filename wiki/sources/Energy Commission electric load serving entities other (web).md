---
title: Energy Commission electric load serving entities other (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, B, california-energy-commission, electricity, utilities, geography, dataset, california, community-choice-aggregator]
elements: [A, B]
origin: web
tier: primary
citable: yes
url: https://services3.arcgis.com/bWPjFyq029ChCGur/arcgis/rest/services/ElectricLoadServingEntities_Other/FeatureServer/0/query?where=1%3D1&outFields=OBJECTID,Acronym,Utility,AgencyNum,Type,HIFLD_ID&outSR=4326&maxAllowableOffset=0.002&geometryPrecision=4&f=geojson
rehost: no
---

# Energy Commission electric load serving entities other (web)

## Citation

California Energy Commission. "Electric Load Serving Entities (Other)," feature layer, as a GeoJSON query result. Published 2025-08-28. https://services3.arcgis.com/bWPjFyq029ChCGur/arcgis/rest/services/ElectricLoadServingEntities_Other/FeatureServer/0/query?where=1%3D1&outFields=OBJECTID,Acronym,Utility,AgencyNum,Type,HIFLD_ID&outSR=4326&maxAllowableOffset=0.002&geometryPrecision=4&f=geojson. Read 2026-12-19. Cached copy: `.cache/web/2026-12-19 Energy Commission electric load serving entities other.geojson`.

## Bottom line

- The file holds 32 service area polygons of California electric load serving entities. None is an investor-owned or publicly owned utility. They are 25 community choice aggregators (CCA), 4 electric cooperatives, 2 tribal utilities and 1 power administration.
- Each polygon has a utility name, an acronym, a type and, for some, an agency number and a Homeland Infrastructure Foundation-Level Data (HIFLD) identifier.
- The file is the companion of the IOU and POU layer ([Energy Commission electric load serving entities IOU and POU (web)](Energy%20Commission%20electric%20load%20serving%20entities%20IOU%20and%20POU%20%28web%29.md)).

## Background

The California Energy Commission publishes this layer on its ArcGIS service. The address in the Citation is a query of that layer. It asks for every feature, six fields, WGS 84 coordinates, an offset of 0.002 and four decimal places. The offset and the decimal places simplify the outlines. The listed CCAs include San Diego Community Power, Peninsula Clean Energy and Clean Power Alliance.

## Key claims

- A federal power administration: "{"OBJECTID":1,"Acronym":"WAPA","Utility":"Western Area Power Administration","AgencyNum":null,"Type":"ADMIN","HIFLD_ID":null}". (Feature 1)
- A tribal utility: "{"OBJECTID":3,"Acronym":"AMPS","Utility":"Aha Macav Power Service","AgencyNum":null,"Type":"Tribal","HIFLD_ID":"58123"}". (Feature 3)
- An electric cooperative: "{"OBJECTID":5,"Acronym":"","Utility":"Plumas-Sierra Rural Electric Cooperative","AgencyNum":73842,"Type":"CO-OP","HIFLD_ID":"15308"}". (Feature 5)
- A community choice aggregator: "{"OBJECTID":25,"Acronym":"SDCP","Utility":"San Diego Community Power (SDCP)","AgencyNum":null,"Type":"CCA","HIFLD_ID":null}". (Feature 25)
- Another: "{"OBJECTID":19,"Acronym":"Peninsula Clean Ener","Utility":"Peninsula Clean Energy","AgencyNum":null,"Type":"CCA","HIFLD_ID":null}". (Feature 19)
- The coordinates are "EPSG:4326": "{"type":"name","properties":{"name":"EPSG:4326"}}". (File header)

## Evidence and method

A government map layer of service areas, as polygons. A count of the "Type" values in the file gives the numbers in the Bottom line: ADMIN 1, Tribal 2, CO-OP 4 and CCA 25. Features 8 to 32 are the CCAs. The four cooperatives and Aha Macav Power Service carry a HIFLD identifier. No CCA has an agency number or a HIFLD identifier.

## Limits

- The file gives no date for the service areas and no description of how the Energy Commission drew them. This page gives the date of the row.
- The query simplifies the outlines. A point near the edge of an area can fall in the wrong polygon.
- The file has no price, rate or sales data. It does not say which entity serves a campus or a laboratory: a map must test a point against the polygons.
- The "Acronym" field is blank, a single space or cut short in some rows, for example "Peninsula Clean Ener". The "Utility" field holds the full name.
- The IOU and POU page says that a CCA is not in the IOU and POU file. This file lists 25 CCAs. The two files cover different entity types.
