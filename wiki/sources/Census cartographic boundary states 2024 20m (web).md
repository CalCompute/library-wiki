---
title: Census cartographic boundary states 2024 20m (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, census-bureau, geography, boundaries, dataset]
elements: [A]
origin: web
tier: primary
citable: yes
url: https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_state_20m.zip
rehost: yes
---

# Census cartographic boundary states 2024 20m (web)

## Citation

U.S. Census Bureau, Geography Division. "2024 Cartographic Boundary File (SHP), State and Equivalent Entities for United States, 1:20,000,000" (cb_2024_us_state_20m.zip). Published 2025-02-20. https://www2.census.gov/geo/tiger/GENZ2024/shp/cb_2024_us_state_20m.zip. Read 2026-12-19. Copy: `raw/web/2026-12-19 Census cartographic boundary states 2024 20m.zip`, with a Markdown copy beside it.

## Bottom line

- The zip holds a shapefile of the outlines of the states and equivalent entities of the United States, made for small-scale maps at 1:20,000,000.
- The Census Bureau says the file is free to use, with acknowledgement, and not for area or perimeter calculation or for geocoding.
- The Markdown copy shows only the metadata and the attribute table. The outlines are in the binary shapefile.

## Background

The Census Bureau makes the cartographic boundary files from its Master Address File and TIGER database. It simplifies them for display. The attribute table has one record for each state or equivalent entity. A record for California has the state code "06", the name "California" and the abbreviation "CA".

## Key claims

- "The 2024 cartographic boundary shapefiles are simplified representations of selected geographic areas from the U.S. Census Bureau's Master Address File / Topologically Integrated Geographic Encoding and Referencing (MAF/TIGER) Database (MTDB)." (Abstract)
- "These files were specifically created to support small-scale thematic mapping." (Purpose)
- "The intended display scale for this file is 1:20,000,000. This file should not be displayed at scales larger than 1:20,000,000." (Use Constraints)
- "These products are free to use in a product or publication, however acknowledgement must be given to the U.S. Census Bureau as the source." (Use Constraints)
- "Cartographic boundary files should not be used for geographic analysis including area or perimeter calculation. Files should not be used for geocoding addresses." (Use Constraints)
- "In addition to the fifty states, the Census Bureau treats the District of Columbia, Puerto Rico, and each of the Island Areas (American Samoa, the Commonwealth of the Northern Mariana Islands, Guam, and the U.S. Virgin Islands) as the statistical equivalents of states for the purpose of data presentation." (Abstract)
- The projection file gives "GEOGCS["GCS_North_American_1983"" (cb_2024_us_state_20m.prj).

## Evidence and method

A government geographic data file. The zip has seven files: the shapefile (.shp, .shx, .dbf, .prj, .cpg) and two ISO metadata files in XML.

## Limits

- The outlines are generalised at 1:20,000,000. They do not suit a map of one state at a larger scale, or a map of a campus or laboratory.
- The Markdown copy does not hold the outlines. Read the original zip to draw them.
- The file has no data on electricity or any other topic. A map joins its own values to the state codes.
