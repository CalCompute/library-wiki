---
title: PG&E Grid Resource Integration Portal user guide (web)
type: source
created: 2026-12-19
updated: 2026-12-19
source_count: 1
tags: [A, electricity, pge, investor-owned-utility, distribution-grid, hosting-capacity, integration-capacity-analysis, load-forecast, dataset-documentation, cpuc, california]
elements: [A]
origin: web
tier: primary
citable: yes
url: https://www.pge.com/assets/pge/docs/about/doing-business-with-pge/pge-grip-user-guide.pdf
rehost: no
---

# PG&E Grid Resource Integration Portal user guide (web)

## Citation

Pacific Gas and Electric Company (PG&E). "Grid Resource Integration Portal User Guide." PDF, 20 pages. Its change log gives one entry: version 2.0, "Document created", 10/25/24. Other dates: not stated. https://www.pge.com/assets/pge/docs/about/doing-business-with-pge/pge-grip-user-guide.pdf. Read 2026-12-19. Cached copy: `.cache/web/2026-12-19 PGE Grid Resource Integration Portal user guide.pdf`, with a Markdown copy beside it.

## Bottom line

- The guide describes PG&E's public data portal for its electric distribution and transmission system. The portal gives hosting capacity, forecast loads, forecast distributed energy resources and planned distribution projects.
- A reader can reach the data in three ways: a map, downloadable files and an API. The guide says neither the portal nor the API needs authentication.
- The guide defines the data (identifiers, layers, columns, terms). It does not print any capacity or load value for a place.

## Background

PG&E is an investor-owned electric utility in California. The portal is built on an Esri ArcGIS Hub platform and has the address grip.pge.com. The guide says PG&E publishes two reports each year with its Distribution Investment Deferral Framework (DIDF) filing. They are the Grid Needs Assessment (GNA) and the Distribution Deferral Opportunity Report (DDOR). The glossary names the California Public Utilities Commission (CPUC) as the source of the High Fire Threat District data, made with Cal Fire.

## Key claims

- "The Grid Resource Integration Portal was established to provide public access to key datasets, including (a) hosting capacity, (b) forecast loads, (c) forecast distributed energy resources (DERs), and (d) planned distribution system projects." (1 Overview)
- "The data portal does not require authentication." (2.1 Map interface)
- "The API does not require authentication." (2.3 Application Programming Interface (API))
- "Transmission data does not follow the same hierarchy as the distribution system." (3.1.1 PG&E Hierarchy and IDs)
- "Load Capacity (kW): Amount of load that can be installed at that location without any thermal or voltage violations at the time the integration capacity analysis was performed." (3.3.1 Map)
- "For Capacity needs, the Deficiency is based on Facility Rating and calculated as the MW overload over the threshold of 100.5% of the Facility Rating." (3.4 DIDF Data)
- "Red on the map (i.e. an ICA output of zero) does not necessarily mean that there isn’t integration capacity at that location – it means an engineer needs to review." (5.1 Data Questions)
- "PG&E uses the 15-100-15 rule to protect customer load information and will redact load data if it contains fewer than 15 non-residential customers, fewer than 100 residential customers, or a single customer makes up more than 15% of the load." (5.1 Data Questions)
- "ICA – Integration Capacity Analysis, often known as Hosting Capacity in other regions." (6 Glossary)

## Evidence and method

The guide is a user manual from the data publisher. It has these parts:

- **Hierarchy.** PG&E has five Distribution Planning Regions. Each has Divisions, then substations, transformer banks, feeders (circuits) and line sections. Line sections are the smallest unit on the portal. Transmission data is a set of transmission lines named by their two substations.
- **System data.** Layers for substations, transmission and distribution lines (by kilovolt), distributed generation and High Fire Threat Districts.
- **Integration Capacity Analysis (ICA) data.** The map shows five views for each line section: load capacity, solar capacity and generation capacity, with and without operational flexibility. Downloads give 576 hourly results for four criteria: thermal, voltage, protection and safety. The FAQ gives 1152 values for each line section before the map takes the minimum.
- **DIDF data.** Layers for planned substation and line projects. Grid needs cover a three-year horizon for line sections and a five-year horizon for feeders and substation banks. Known loads have a type: residential, commercial, industrial, agriculture or transportation. Forecast distributed energy resources for each feeder are in megawatts, with electric vehicle charging by type.
- **Formats.** A file geodatabase, a shapefile, an Excel report file and zipped CSV files for each feeder. The map exports CSV, JSON and GeoJSON. The API is an ArcGIS Feature Service (REST).
- **Contact.** Questions go to GRIP.data@pge.com.

## Limits

- The guide gives no capacity, load or forecast value for any site or feeder. A reader needs the portal data for that.
- It does not mention data centers, artificial intelligence or CalCompute. Its load types are residential, commercial, industrial, agriculture and transportation.
- The change log has one entry (version 2.0, 10/25/24). The portal may have changed since. The guide lists a data dictionary and tutorials as "coming soon", and one cross-reference reads "see section X".
- The guide says ICA values are not calculated for single-phase lines or for the secondary network. PG&E redacts the safety column and some feeder and substation load profiles under the 15-100-15 rule.
- The Markdown copy of the PDF splits some tables, so some row labels sit out of line with their text. The PDF is the authority.
