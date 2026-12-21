---
title: DWR SGMA 2019 basin prioritization (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, california-department-of-water-resources, groundwater, water, geography, dataset, california]
elements: [A]
origin: web
tier: primary
citable: yes
url: https://utility.arcgis.com/usrsvcs/servers/3201d08b19bc454596c46c0ac1cc7564/rest/services/i08_B118_SGMA_2019_Basin_Prioritization/MapServer/1/query?where=1%3D1&outFields=atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Number%2Catlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Name%2Catlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Area_SqMiles%2Catlas_wmas.SDE.i08_SGMA_2019_Basin_Prioritization.Priority&outSR=4326&maxAllowableOffset=0.003&geometryPrecision=3&f=geojson
rehost: no
---

# DWR SGMA 2019 basin prioritization (web)

## Citation

California Department of Water Resources (DWR). "i08_SGMA_2019_Basin_Prioritization," map service layer 1, as a GeoJSON query result. Publication date not stated. https://utility.arcgis.com/usrsvcs/servers/3201d08b19bc454596c46c0ac1cc7564/rest/services/i08_B118_SGMA_2019_Basin_Prioritization/MapServer/1/query?where=1%3D1&outFields=atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Number%2Catlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Name%2Catlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Area_SqMiles%2Catlas_wmas.SDE.i08_SGMA_2019_Basin_Prioritization.Priority&outSR=4326&maxAllowableOffset=0.003&geometryPrecision=3&f=geojson. Fetched 2026-12-19. Read 2026-12-19. Cached copy: `.cache/web/2026-12-19 DWR SGMA 2019 basin prioritization.geojson`.

## Bottom line

- The file holds 515 groundwater basin and subbasin polygons of California. Each has a basin number, a name, an area in square miles and a Priority.
- The Priority is one of four values: 46 basins are High, 48 Medium, 11 Low and 410 Very Low.
- The file gives no meaning for the Priority values and no date other than "2019" in the layer name.

## Background

DWR publishes this layer on an ArcGIS map service. The address in the Citation is a query of layer 1. It asks for every feature, four fields, WGS 84 coordinates, an offset of 0.003 and three decimal places. The offset and the decimal places simplify the outlines. The layer name has the letters SGMA. The file does not spell them out.

## Key claims

- The file is a "FeatureCollection" of 515 features, with "Polygon" geometry for 486 and "MultiPolygon" geometry for 29. (File header and geometry of each feature)
- A High basin: "{"atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Number":"5-022.01","atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Name":"SAN JOAQUIN VALLEY - EASTERN SAN JOAQUIN","atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Area_SqMiles":1195.004,"atlas_wmas.SDE.i08_SGMA_2019_Basin_Prioritization.Priority":"High"}". (Basin 5-022.01)
- A High basin on the coast: "{"atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Number":"3-001","atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Name":"SANTA CRUZ MID-COUNTY","atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Area_SqMiles":56.049,"atlas_wmas.SDE.i08_SGMA_2019_Basin_Prioritization.Priority":"High"}". (Basin 3-001)
- A Medium basin: "{"atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Number":"8-001","atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Name":"COASTAL PLAIN OF ORANGE COUNTY","atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Area_SqMiles":350.353,"atlas_wmas.SDE.i08_SGMA_2019_Basin_Prioritization.Priority":"Medium"}". (Basin 8-001)
- A Very Low basin: "{"atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Number":"6-065","atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Basin_Subbasin_Name":"COTTONWOOD SPRING AREA","atlas_wmas.SDE.i08_B118_CA_GroundwaterBasins.Area_SqMiles":6.089,"atlas_wmas.SDE.i08_SGMA_2019_Basin_Prioritization.Priority":"Very Low"}". (Basin 6-065)

## Evidence and method

A government map layer of groundwater basins with one attribute, the Priority. A count of the file gives these totals. The area is the sum of each basin's `Area_SqMiles` value.

| Priority | Basins | Area (square miles) |
| --- | --- | --- |
| High | 46 | 19,555 |
| Medium | 48 | 7,731 |
| Low | 11 | 2,823 |
| Very Low | 410 | 31,887 |

The basin numbers start with a digit from 1 to 9. The file does not say what the digit means. The coordinates span longitude -124.359 to -114.226 and latitude 32.534 to 42.004.

## Limits

- The file does not say what SGMA stands for, what the four Priority values mean, or how DWR set them. The layer name is the only date: "2019".
- The query simplifies the outlines. A point near the edge of a basin can fall in the wrong polygon.
- The file has no data on groundwater use, supply, depletion or rules for a basin. It does not name a data center, a campus or a laboratory. A map must test a point against the polygons.
- A basin polygon does not show which water supplier serves a site. The file has no supplier data.
- The area totals in Evidence and method come from this page's count of the file. DWR does not state them.
