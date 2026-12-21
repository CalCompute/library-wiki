---
title: Energy Commission electric load serving entities IOU and POU (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, B, california-energy-commission, electricity, utilities, geography, dataset, california]
elements: [A, B]
origin: web
tier: primary
citable: yes
url: https://services3.arcgis.com/bWPjFyq029ChCGur/arcgis/rest/services/ElectricLoadServingEntities_IOU_POU/FeatureServer/0/query?where=1%3D1&outFields=OBJECTID,Acronym,Utility,AgencyNum,Type,HIFLD_ID&outSR=4326&maxAllowableOffset=0.002&geometryPrecision=4&f=geojson
rehost: no
---

# Energy Commission electric load serving entities IOU and POU (web)

## Citation

California Energy Commission. "Electric Load Serving Entities (IOU and POU)," feature layer, as a GeoJSON query result. Published 2026-11-17. https://services3.arcgis.com/bWPjFyq029ChCGur/arcgis/rest/services/ElectricLoadServingEntities_IOU_POU/FeatureServer/0/query?where=1%3D1&outFields=OBJECTID,Acronym,Utility,AgencyNum,Type,HIFLD_ID&outSR=4326&maxAllowableOffset=0.002&geometryPrecision=4&f=geojson. Read 2026-12-19. Cached copy: `.cache/web/2026-12-19 Energy Commission electric load serving entities IOU and POU.geojson`.

## Bottom line

- The file holds 54 service area polygons of California electric utilities: 6 investor-owned utilities (IOU) and 48 publicly owned utilities (POU).
- Each polygon has a utility name, an agency number, a type (IOU or POU) and, for the IOUs, a Homeland Infrastructure Foundation-Level Data (HIFLD) identifier.
- The six IOUs are PacifiCorp, San Diego Gas & Electric, Bear Valley Electric Service, Southern California Edison, Pacific Gas & Electric Company and Liberty Utilities.

## Background

The California Energy Commission publishes this layer on its ArcGIS service. The address in the Citation is a query of that layer. It asks for every feature, six fields, WGS 84 coordinates, an offset of 0.002 and four decimal places. The offset and the decimal places simplify the outlines. Two rows name the same utility: "City of Vernon Municipal Light Department" has two polygons, with object numbers 45 and 54.

## Key claims

- Each feature has these properties, for example "{"OBJECTID":5,"Acronym":"SDG&E","Utility":"San Diego Gas & Electric","AgencyNum":80402,"Type":"IOU","HIFLD_ID":"16609"}". (Feature 5)
- Southern California Edison: "{"OBJECTID":55,"Acronym":"SCE","Utility":"Southern California Edison","AgencyNum":86250,"Type":"IOU","HIFLD_ID":"17609"}". (Feature 55)
- Pacific Gas & Electric: "{"OBJECTID":56,"Acronym":"PG&E","Utility":"Pacific Gas & Electric Company","AgencyNum":71021,"Type":"IOU","HIFLD_ID":"14328"}". (Feature 56)
- A municipal utility: "{"OBJECTID":31,"Acronym":"LADWP","Utility":"Los Angeles Department of Water & Power","AgencyNum":58970,"Type":"POU","HIFLD_ID":null}". (Feature 31)
- Another: "{"OBJECTID":12,"Acronym":" ","Utility":"City of Riverside","AgencyNum":77742,"Type":"POU","HIFLD_ID":null}". (Feature 12)
- The coordinates are "EPSG:4326": "{"type":"name","properties":{"name":"EPSG:4326"}}". (File header)

## Evidence and method

A government map layer of utility service areas, as polygons. The HIFLD_ID of three IOUs equals the utility number that the Form EIA-861 files give: Pacific Gas & Electric (14328), San Diego Gas & Electric (16609) and Southern California Edison (17609) ([EIA-861 2025 annual electric power industry data (web)](EIA-861%202025%20annual%20electric%20power%20industry%20data%20%28web%29.md)).

## Limits

- The file gives no date for the service areas and no description of how the Energy Commission drew them. This page gives the date of the row.
- The outlines are simplified by the query. A point near the edge of an area can fall in the wrong polygon.
- The file has no price, rate or sales data. It does not say which utility serves a campus or a laboratory: a map must test a point against the polygons.
- A utility can have more than one polygon. City of Vernon Municipal Light Department has two.
- It lists the six IOUs only. A community choice aggregator or an energy service provider that sells power in an area is not in the file. San Diego Community Power, for example, is not in the file ([San Diego Community Power nonresidential rates page (web)](San%20Diego%20Community%20Power%20nonresidential%20rates%20page%20%28web%29.md)).
