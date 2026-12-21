---
url: https://datavista.cccco.edu/metrics/338
fetched: 2026-12-08
publisher: "California Community Colleges Chancellor's Office"
published: unknown
original: 2026-12-08 CCC Data Vista metric 802S living wage after exit.html
rehost: yes
---

_Markdown copy of 2026-12-08 CCC Data Vista metric 802S living wage after exit.html, made 2026-12-20. The original is the authority._
## Spotlight on our schools

You can spot the following schools in our homepage video (in order of appearance):

* Butte College
* Laney College
* Cypress College
* Moorpark College
* Solano Community College

Export in progress...

We'll notify you when ready

## Export Complete

Move

Your export is complete!
Get Files

[Skip to main content](#main)

[Data Vista](https://datavista.cccco.edu/)

* Data Views
  + [Reports](/data_views/reports)
  + [Insights](/data_views/insights)
  + [Metric Themes](/data_views/metric_themes)
  + [Single Metric](/data_views/single_metric)
  + ---
  + [Download Data](/exports/new)

  ---

  + [Upload Data](/data-exchange)
* [Resources](/resources)
* [Dictionary](/metrics)
* [News & Events](/news)
* [About](/about)
* [Contact](/contact)
* Take a tour

  Tour: DataVista Platform

  [View the transcript](/resources/81/transcript)

# Metric Definition Dictionary

## 802S (T,U,W,Y,Z): Proportion of Students After Exit Who Attained the Living Wage

Among students in selected student journey who exited the community college system and who did not transfer to any postsecondary institution, the proportion who attained the district county living wage for a single adult measured immediately following the academic year of exit

**Value Type**

Percentage and number of students included in the equation

**Data Source(s)**

Chancellor's Office Management Information System

Employment Development Department Unemployment Insurance Dataset

National Student Clearinghouse

CSU/UC Cohort Match

Insight Center for Community Economic Development

### Notes

Also called: Attained Living Wage

For the 2023-24 build, 2024 single adult living wages will be used.

This metric is adjusted for inflation. The SCFF does not adjust for inflation for this metric. Therefore, this metric will not align with the SCFF.

Unemployment Insurance data contain wages only for those employed in an occupation or industry covered by Unemployment Insurance in California. This excludes individuals employed by the military or federal government, and those who are self-employed, employed out of state, unemployed, or not in the workforce after completion of an award.

A student's academic year of exit is the end of the academic year in which they were last enrolled in the community college system

Quarterly wages will always be calculated using Q4 of the year of exit (i.e., if a student was last enrolled in 2017-18, earnings will be calculated using wages in October-December 2018)

Living wages are based on the county where the college district is located (if located in more than one county than county with the greatest overlap was chosen - Gavilan in San Bento and Yosemite in El Dorado).

[COLA Table for 2024-25](https://datavista.cccco.edu/resources/47)

### Data Elements

**COMIS:**

[GI03 Term-Identifier](https://webdata.cccco.edu/ded/gi/gi03.pdf)

[SX Domain and Format](https://webdata.cccco.edu/ded/sx/sx_domain.pdf)

Transfer Bucket

### Calculations

Pseudocode

Show

#### Calculate median annual earnings and compare to living wage for a single adult for [505S](/metrics/273) Students Who Exited Higher Education and Who Were Employed in the Second Fiscal Quarter After Exit:

**Were matched in the UI wage file**

`Wage record found in the second fiscal quarter following the selected year`

**AND annualize earnings in the second fiscal quarter after the academic year of exit**

`AND multiply quarterly fiscal wages by four, using the quarterly wages in the second fiscal quarter immediately following the selected year`

**AND adjust for inflation**

`AND use the COLA table in the notes to adjust for inflation`

**AND determine whether total earnings for each student equaled or exceeded the 2024 living wage**

`AND compare annual wages for each student to living wage for single adult for the county in which the district is located`

**AND count students at the selected college where enrolled as a [122SX](/metrics/250), [122SY](/metrics/251), [122SZ](/metrics/252), [122SU](/metrics/253), [122SW](/metrics/249) in the selected year**

### Programs

MIS: Course Enrollments

### Denominator

[505S](/metrics/273) All Students Who Exited Higher Education and Who Were Employed in the Second Fiscal Quarter After Exit for [802SW](/metrics/338)

Search Metrics

[Download PDF](/metrics/338.pdf)

### Last Updated

08/17/2026

### Student Group

Comprehensive Snapshot

### Report

[Labor Market and Outcomes](/data_views/labor_market_outcomes)
[Strong Workforce Program](/data_views/swp_report)
[Vision 2030](/data_views/vision_2030_report)

### Metric Type

Employment and Earnings

### Subjourney

T,U,W,Y,Z

[View Background Info](/background-info/S)

[back to top](#skiptocontent "back to top")

[![Powered by California Community Colleges](/assets/logo-ccc-8d09c740e0634de978270b2c38e67cec3a42145c447488773ecbcb4bd7d7754f.svg)](https://www.cccco.edu)

**Built in partnership with
[WestEd](https://www.wested.org)**

Copyright ©2024-2026 California Community Colleges Chancellor's Office

[Contact Us](/contact)
|
[Privacy Statement](https://www.cccco.edu/Privacy-Statement)
|
[Terms of Use](https://www.cccco.edu/Terms-of-Use)
|
[Accessibility](https://www.cccco.edu/Accessibility)
|
[Admin Login](/users/sign_in)
