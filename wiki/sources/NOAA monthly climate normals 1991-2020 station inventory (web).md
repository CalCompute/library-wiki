---
title: NOAA monthly climate normals 1991-2020 station inventory (web)
type: source
created: 2026-12-26
updated: 2026-12-26
source_count: 1
tags: [A, climate, weather-stations, noaa, dataset, station-list, siting-data]
elements: [A]
origin: web
tier: primary
citable: yes
url: https://www.ncei.noaa.gov/data/normals-monthly/1991-2020/doc/inventory_30yr.txt
rehost: yes
---

# NOAA monthly climate normals 1991-2020 station inventory (web)

## Citation

NOAA National Centers for Environmental Information (NCEI). *Monthly climate normals 1991-2020: station inventory* (file `inventory_30yr.txt`). National Oceanic and Atmospheric Administration, 2021-04-28.

https://www.ncei.noaa.gov/data/normals-monthly/1991-2020/doc/inventory_30yr.txt. The consortium's wiki fetched it 2026-12-26. Read 2026-12-26. Copy: [`raw/web/2026-12-26 NOAA monthly climate normals 1991-2020 station inventory.md`](../../raw/web/2026-12-26%20NOAA%20monthly%20climate%20normals%201991-2020%20station%20inventory.md) (original: `.txt` beside it).

## Bottom line

- The file is a plain-text list of weather stations. It carries no header and no prose.
- Each row gives a station identifier, latitude, longitude, elevation, a two-letter state or territory code and a station name. Some rows add a network flag and a numeric code.
- The copy holds 15,615 station rows. Of these, 768 carry the code CA.

## Background

The file sits in the `doc` folder of the 1991-2020 monthly normals data, and its name says it lists the stations for the 30-year normals. The file has no header. The column meanings below come from reading the rows, not from a legend in the file. The Markdown copy is the text file with a one-line note before the rows.

## Key claims

The file makes no statements. The rows below show its format and cite stations in California.

- "USW00023285 37.6928 -121.8144 119.8 CA LIVERMORE MUNI AP" (row USW00023285)
- "USW00003131 32.8158 -117.1394 127.1 CA SAN DIEGO MONTGOMERY FLD" (row USW00003131)
- "USC00040693 37.8744 -122.2606 94.5 CA BERKELEY HCN" (row USC00040693)
- "US1CASD0027 32.7465 -117.1098 104.9 CA SAN DIEGO 3.5NE" (row US1CASD0027)
- "AQW00061705 -14.3306 -170.7136 3.7 AS PAGO PAGO WSO AP GSN 91765" (row AQW00061705)

## Evidence and method

This is a government station inventory. It is data, not analysis. A reader can use the coordinates and elevation to match a site to the nearest station. Station identifiers differ in form: some start with `USW`, some with `USC` and some with `US1`. The file does not explain these prefixes. It does not give the normals themselves (temperature or precipitation values).

## Limits

- The file has no header, no field definitions and no date. The library read the field meanings from the rows.
- It lists stations only. It holds no climate values, no period of record and no data-quality note.
- The flags `GSN` and `HCN` appear on some rows. The file does not define them.
- The rows carry state, territory and province codes, for example `CA`, `AS`, `GU` and `ON`. The counts above are a script count on the Markdown copy.
