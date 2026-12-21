---
title: NOAA OCM sea level rise inundation mapping methods (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, noaa, sea-level-rise, inundation, coastal, siting, hazard, method]
elements: [A]
origin: web
tier: primary
citable: yes
url: https://coast.noaa.gov/data/digitalcoast/pdf/slr-inundation-methods.pdf
rehost: yes
---

# NOAA OCM sea level rise inundation mapping methods (web)

## Citation

NOAA Office for Coastal Management (OCM). "Detailed Method for Mapping Sea Level Rise Inundation." Method description, 5 pages, January 2017. https://coast.noaa.gov/data/digitalcoast/pdf/slr-inundation-methods.pdf

Rehosted: `raw/web/2026-12-19 NOAA OCM sea level rise inundation mapping methods.pdf`, with its Markdown copy beside it. Fetched 2026-12-19. Read 2026-12-19.

## Bottom line

- The document describes how NOAA OCM maps sea level rise inundation for its Sea Level Rise Viewer. The method is a "modified bathtub approach".
- It adds a sea level rise amount to a tidal surface at mean higher high water (MHHW). It subtracts the ground elevation to find the depth. It keeps the area that connects to the open ocean. It shows low-lying areas of more than one acre that do not connect as a separate class.
- NOAA states that the data are for planning, education and awareness only. They are not for site-specific analysis, navigation or permitting.

## Background

NOAA OCM is a federal office. The address of this file is in the digitalcoast folder of coast.noaa.gov. The document dates from January 2017. It describes the steps in the software ArcGIS 10.3.1 with the Spatial Analyst extension.

## Key claims

- "Generally, this process can be described as a modified bathtub approach that attempts to account for local and regional tidal variability and hydrological connectivity." (Introduction)
- "These data are for planning, educational, and awareness purposes only and should not be used for site-specific analysis, navigation, or permitting." (Caveats and Assumptions)
- "The mapping does not incorporate future changes in coastal geomorphology and assumes present conditions will persist, which will not be the case." (Caveats and Assumptions)
- "Map sea level rise on top of mean higher high water (MHHW)" (Goals of Mapping)
- "Preserve hydrologically unconnected areas greater than one acre in size, but display separately from hydrologically connected inundation" (Goals of Mapping)
- "Subtract DEM values from water surface to derive initial inundation depth grid." (Process, step 2)

## Evidence and method

This is a method description. It has two ways to make the tidal surface: interpolation from tide gauges, and NOAA's VDatum software. VDatum points should be about 500 m (1500 feet) apart.

The mapping steps use three inputs. They are a digital elevation model (DEM), the tidal surface in the North American Vertical Datum of 1988 (NAVD88), and the sea level rise values. A region-grouping step finds the area that connects to the ocean. A separate step keeps low-lying areas of more than one acre that do not connect. For a DEM with 10 m cells, the document says that 40 cells make one acre.

## Limits

- The document gives no sea level rise value for California and no map. For the State's own guidance, see [OPC State of California Sea Level Rise Guidance page (web)](OPC%20State%20of%20California%20Sea%20Level%20Rise%20Guidance%20page%20%28web%29.md).
- It says the DEM has no "detailed pipe network analysis, or engineering grade hydrologic analysis". Culverts and ditches may be missing.
- It does not cover storm surge, waves or groundwater rise.
- The method is from 2017. The document does not say if NOAA has changed it since.
- It does not mention a data center, computing or artificial intelligence.
