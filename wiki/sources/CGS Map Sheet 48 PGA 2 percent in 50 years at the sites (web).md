---
title: CGS Map Sheet 48 PGA 2 percent in 50 years at the sites (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, california-geological-survey, earthquake, ground-shaking, siting, hazard, dataset, geography, laboratories, uc]
elements: [A]
origin: web
tier: primary
citable: yes, attributed
url: https://gis.conservation.ca.gov/server/rest/services/CGS/MS48_GroundMotion_PGA_2pc50/ImageServer/getSamples?geometry=%7B%22points%22%3A+%5B%5B-118.17153%2C+34.184546%5D%2C+%5B-122.249379%2C+37.877117%5D%2C+%5B-121.71734%2C+37.6798%5D%2C+%5B-122.05903%2C+37.41904%5D%2C+%5B-122.20422%2C+37.42125%5D%2C+%5B-121.71074%2C+37.67978%5D%2C+%5B-122.260463%2C+37.871918%5D%2C+%5B-121.749567%2C+38.539667%5D%2C+%5B-117.841248%2C+33.648434%5D%2C+%5B-120.424944%2C+37.366237%5D%2C+%5B-117.32741%2C+33.97246%5D%2C+%5B-117.235866%2C+32.877749%5D%2C+%5B-122.458489%2C+37.763737%5D%2C+%5B-119.846426%2C+34.416297%5D%2C+%5B-122.058801%2C+36.995584%5D%2C+%5B-118.442179%2C+34.07178%5D%5D%2C+%22spatialReference%22%3A+%7B%22wkid%22%3A+4326%7D%7D&geometryType=esriGeometryMultipoint&returnFirstValueOnly=true&f=json
rehost: yes
---

# CGS Map Sheet 48 PGA 2 percent in 50 years at the sites (web)

## Citation

California Geological Survey (CGS). "MS48_GroundMotion_PGA_2pc50," image service, `getSamples` query for 16 points. Publication date not stated. The address is the query: it carries the 16 longitude and latitude pairs. https://gis.conservation.ca.gov/server/rest/services/CGS/MS48_GroundMotion_PGA_2pc50/ImageServer/getSamples?geometry=%7B%22points%22%3A+%5B%5B-118.17153%2C+34.184546%5D%2C+%5B-122.249379%2C+37.877117%5D%2C+%5B-121.71734%2C+37.6798%5D%2C+%5B-122.05903%2C+37.41904%5D%2C+%5B-122.20422%2C+37.42125%5D%2C+%5B-121.71074%2C+37.67978%5D%2C+%5B-122.260463%2C+37.871918%5D%2C+%5B-121.749567%2C+38.539667%5D%2C+%5B-117.841248%2C+33.648434%5D%2C+%5B-120.424944%2C+37.366237%5D%2C+%5B-117.32741%2C+33.97246%5D%2C+%5B-117.235866%2C+32.877749%5D%2C+%5B-122.458489%2C+37.763737%5D%2C+%5B-119.846426%2C+34.416297%5D%2C+%5B-122.058801%2C+36.995584%5D%2C+%5B-118.442179%2C+34.07178%5D%5D%2C+%22spatialReference%22%3A+%7B%22wkid%22%3A+4326%7D%7D&geometryType=esriGeometryMultipoint&returnFirstValueOnly=true&f=json

Rehosted: `raw/web/2026-12-19 CGS Map Sheet 48 PGA 2 percent in 50 years at the sites.md`. The handed file is a Markdown extract of the service reply: a table of the 16 sites, with each point and its value. Fetched 2026-12-19. Read 2026-12-19.

## Bottom line

- The table gives the peak ground acceleration (PGA) in g, with a 2% chance of exceedance in 50 years, at 16 named sites. The sites are UC campuses and national laboratories of California.
- The values run from 0.303 g at UC Merced to 1.274 g at Lawrence Berkeley National Laboratory. Four sites are above 1.0 g.
- Every value comes at a cell size of 100 meters.

## Background

The California Geological Survey publishes the ground-motion layer of its Map Sheet 48. The [Map Sheet 48 page](CGS%20Map%20Sheet%2048%20Earthquake%20Shaking%20Potential%20for%20California%20page%20%28web%29.md) describes the layer. This file is the reply of the image service to a query for 16 points. The query asks for the first value only. The query carries coordinates only. The extract adds the site names.

## Key claims

- "Peak ground acceleration in g with a 2% chance of exceedance in 50 years at each site, at the service's cell size (resolution, meters)." (extract, opening line)
- "| Lawrence Berkeley National Laboratory | -122.249379 | 37.877117 | 1.274119735 | 100 |" (extract table)
- "| UC Berkeley | -122.260463 | 37.871918 | 1.231863856 | 100 |" (extract table)
- "| SLAC National Accelerator Laboratory | -122.20422 | 37.42125 | 1.207111835 | 100 |" (extract table)
- "| UC Merced | -120.424944 | 37.366237 | 0.303245455 | 100 |" (extract table)

## Evidence and method

The table has these values, in g:

- 1.0 g or more: Lawrence Berkeley National Laboratory 1.274, UC Berkeley 1.232, SLAC National Accelerator Laboratory 1.207 and UC Santa Barbara 1.103.
- From 0.9 g to under 1.0 g: Jet Propulsion Laboratory 0.969, Lawrence Livermore National Laboratory 0.971, Sandia National Laboratories, Livermore 0.975, UC San Francisco 0.982, UC Riverside 0.939 and UCLA 0.930.
- Below 0.9 g: NASA Ames Research Center 0.826, UC Santa Cruz 0.786, UC San Diego 0.784, UC Irvine 0.660, UC Davis 0.478 and UC Merced 0.303.

The grid file has close values at the cell nearest each point. UC Berkeley 1.2353 g, Lawrence Berkeley National Laboratory 1.273 g and UC Merced 0.3002 g. See [CGS Map Sheet 48 PGA 2 percent in 50 years grid (web)](CGS%20Map%20Sheet%2048%20PGA%202%20percent%20in%2050%20years%20grid%20%28web%29.md).

## Limits

- The table gives a hazard value at a point. It does not evaluate a building site, a soil or a structure.
- It does not say who chose the 16 sites, or what coordinate stands for each one.
- It does not give the model, the date of the model or the site condition. The Map Sheet 48 page gives those.
- It holds one hazard level (2% in 50 years). It holds no other level and no shaking intensity.
- The table does not mention computing, a data center or artificial intelligence.
