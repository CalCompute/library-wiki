---
title: CGS Map Sheet 48 PGA 2 percent in 50 years grid (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, california-geological-survey, earthquake, ground-shaking, siting, hazard, dataset, geography]
elements: [A]
origin: web
tier: primary
citable: yes, attributed
url: https://gis.conservation.ca.gov/server/rest/services/CGS/MS48_GroundMotion_PGA_2pc50/ImageServer/exportImage?bbox=-124.6%2C32.4%2C-114.0%2C42.1&bboxSR=4326&imageSR=4326&size=530%2C485&format=tiff&pixelType=F32&compression=None&interpolation=RSP_NearestNeighbor&f=image
rehost: yes
---

# CGS Map Sheet 48 PGA 2 percent in 50 years grid (web)

## Citation

California Geological Survey (CGS). "MS48_GroundMotion_PGA_2pc50," image service, `exportImage` request for the box from -124.6, 32.4 to -114.0, 42.1, at a size of 530 by 485 cells, as a table of longitude, latitude and value. Publication date not stated. https://gis.conservation.ca.gov/server/rest/services/CGS/MS48_GroundMotion_PGA_2pc50/ImageServer/exportImage?bbox=-124.6%2C32.4%2C-114.0%2C42.1&bboxSR=4326&imageSR=4326&size=530%2C485&format=tiff&pixelType=F32&compression=None&interpolation=RSP_NearestNeighbor&f=image

Rehosted: `raw/web/2026-12-19 CGS Map Sheet 48 PGA 2 percent in 50 years grid.csv`, with its Markdown copy beside it. The Markdown copy is large, about 3 MB. Fetched 2026-12-19. Read 2026-12-19.

## Bottom line

- The file is a coarse grid of 106,357 points over California and its borders. Each point has a longitude, a latitude and a peak ground acceleration (PGA) in g.
- The PGA has a 2% chance of exceedance in 50 years. The values run from 0.0101 g to 4.9139 g, with a median of 0.5394 g.
- Points are 0.02 degrees apart, about 2 km. The data of the California Geological Survey (CGS) Map Sheet 48 has a spacing of 0.01 degrees.

## Background

CGS publishes the ground-motion layer of its [Map Sheet 48](CGS%20Map%20Sheet%2048%20Earthquake%20Shaking%20Potential%20for%20California%20page%20%28web%29.md) on an image service. A request for an image of the whole state, at 530 by 485 cells, returns a raster. The nearest-neighbor method picks each cell. The file is a table made from the raster. It has three columns and no header text beyond their names.

## Key claims

- "lon,lat,pga_g" is the header line of the CSV file. (line 1)
- "-117.47,42.09,0.2202" is the first data row. (line 2)
- "-124.59" is the smallest longitude and "-114.01" the largest. "32.41" is the smallest latitude and "42.09" the largest. (columns lon and lat)
- The file has 106,357 data rows. (count of rows)

## Evidence and method

A count of the file gives these totals:

- Longitude has 527 distinct values and latitude has 481. Both step by 0.02 degrees.
- The raster has 257,050 cells (530 by 485). The file has 106,357 rows. The file does not say why the other cells have no row.
- The median is 0.5394 g. In 11,936 points the value is 1.0 g or more. In 6,693 points it is below 0.2 g.
- The largest value, 4.9139 g, appears in four distant points: -117.31, 41.05; -114.75, 41.05; -114.75, 38.49; and -122.43, 33.37. The file does not say why it repeats.
- 87 more points are above 3 g and below 4.9139 g.

The cell nearest to a site is close to the site value in [CGS Map Sheet 48 PGA 2 percent in 50 years at the sites (web)](CGS%20Map%20Sheet%2048%20PGA%202%20percent%20in%2050%20years%20at%20the%20sites%20%28web%29.md). For UC Berkeley the cell gives 1.2353 g. The site value is 1.2319 g.

## Limits

- The grid is coarse. A cell is about 2 km wide, so a value does not describe one building site.
- The file does not give the unit of the value beyond the name "pga_g", the hazard level, the model or the date. The service name "MS48_GroundMotion_PGA_2pc50" and the Map Sheet 48 page give them.
- The box is wider than the State, so some points lie outside it. The file does not mark which points are in California.
- The file does not name a data center, a campus or a laboratory.
