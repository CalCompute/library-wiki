---
title: CGS Alquist-Priolo earthquake fault zones layer (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, california-geological-survey, earthquake, fault-rupture, siting, hazard, dataset, geography]
elements: [A]
origin: web
tier: primary
citable: yes, attributed
url: https://services2.arcgis.com/zr3KAIbsRSUyARHG/arcgis/rest/services/CGS_Alquist_Priolo_Fault_Zones/FeatureServer/0/query?where=1%3D1&outFields=QUAD_NAME%2CZN_RELEASED%2CZN_REVISED&outSR=4326&geometryPrecision=5&resultRecordCount=2000&orderByFields=OBJECTID&f=geojson
rehost: no
---

# CGS Alquist-Priolo earthquake fault zones layer (web)

## Citation

California Geological Survey (CGS). "CGS_Alquist_Priolo_Fault_Zones," feature service layer 0, as a GeoJSON query result. Publication date not stated. https://services2.arcgis.com/zr3KAIbsRSUyARHG/arcgis/rest/services/CGS_Alquist_Priolo_Fault_Zones/FeatureServer/0/query?where=1%3D1&outFields=QUAD_NAME%2CZN_RELEASED%2CZN_REVISED&outSR=4326&geometryPrecision=5&resultRecordCount=2000&orderByFields=OBJECTID&f=geojson

Not rehosted: the address is not a government host and the file has no open licence. Cached copy: `.cache/web/2026-12-19 CGS Alquist-Priolo earthquake fault zones.geojson`, with its Markdown copy beside it. Fetched 2026-12-19. Read 2026-12-19.

## Bottom line

- The file holds 1,451 earthquake fault zone polygons of California. Each has a quadrangle name, a release date and a revised flag.
- The release dates run from 1974-07-01 to 2026-11-19. In 265 polygons the revised flag is "Y". In 1,186 it is "N".
- The file gives no meaning for its field names. The row of the Suggestions page names CGS as the publisher.

## Background

The service name has the words "Alquist_Priolo_Fault_Zones". The CGS page on the [Alquist-Priolo Earthquake Fault Zones](CGS%20Alquist-Priolo%20Earthquake%20Fault%20Zones%20page%20%28web%29.md) says that CGS maps these zones around active faults, quadrangle by quadrangle. The query asks for up to 2,000 records, three fields, WGS 84 coordinates and five decimal places. The result has 1,451 records and no flag that says more records exist.

## Key claims

- The file is a "FeatureCollection" of 1,451 features. Of these, 1,450 have "Polygon" geometry and one has "MultiPolygon" geometry. (file header and geometry of each feature)
- The oldest release date: "{"QUAD_NAME":"Annapolis","ZN_RELEASED":"1974-07-01","ZN_REVISED":"N"}". (feature properties)
- A typical record: "{"QUAD_NAME":"Agua Caliente Springs","ZN_RELEASED":"1980-01-01","ZN_REVISED":"N"}". (first feature)
- A revised record: "{"QUAD_NAME":"Alamorio","ZN_RELEASED":"1990-01-01","ZN_REVISED":"Y"}". (feature properties)
- The newest release date: "{"QUAD_NAME":"Clayton;Vinehill;Walnut Creek","ZN_RELEASED":"2026-11-19","ZN_REVISED":"Y"}". (feature properties)

## Evidence and method

A count of the file gives these totals. The file has 558 different quadrangle names. Some names repeat, because one quadrangle can have more than one polygon. The release years by decade are: 1970s, 246 polygons; 1980s, 489; 1990s, 495; 2000s, 28; 2010s, 98; 2020s, 95. The file has no zone widths, fault names or county names. A map must test a point against the polygons.

## Limits

- The file does not say what QUAD_NAME, ZN_RELEASED or ZN_REVISED mean. This page reads them as the quadrangle, the release date of its official map, and a revised flag. The file does not confirm it.
- The file names no publisher. The CGS page of the same subject is the cited basis for the name.
- It holds only the fault zone outlines. It has no data on fault activity, on shaking or on any site.
- The file does not name a data center, a campus or a laboratory.
