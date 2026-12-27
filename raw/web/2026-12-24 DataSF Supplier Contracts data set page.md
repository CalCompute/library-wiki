---
url: https://data.sf.gov/City-Management-and-Ethics/Supplier-Contracts/cqi5-hm2d
fetched: 2026-12-24
publisher: "City and County of San Francisco, Office of the Controller (DataSF)"
published: 2026-12-21
original: 2026-12-24 DataSF Supplier Contracts data set page.html
rehost: yes
---

_Markdown copy of 2026-12-24 DataSF Supplier Contracts data set page.html, made 2026-12-24. The original is the authority._
[Skip to main content](#dslp-main-heading "Skip to main content")

**Our website address recently changed from data.sfgov.org to data.sf.gov. This change should not affect how you use the Open Data Portal.**

API queries or hardcoded links pointing to data.sfgov.org must be updated to use data.sf.gov to avoid interruption. [Click here for help or to learn more](https://sfdigitalservices.gitbook.io/dataset-explainers/open-data-portal-website-update)

[![Seal of the City and County of San Francisco](https://www.sf.gov/themes/custom/sfgovpl/logo.svg)DataSF | Open Data Portal](/)

Search

[Sign In](/login)

Menu

## Menu

Close

[Sign In](/login)

Search

# Supplier Contracts

AboutDataRelated Content

Actions

## Access this Dataset via OData

Use OData to open the dataset in tools like Excel or Tableau. This provides a direct connection to the data that can be refreshed on-demand within the connected application.

Tableau users should select the OData v2 endpoint option.

[Socrata OData Documentation](https://support.socrata.com/hc/en-us/articles/115005364207)

###### OData Endpoint

OData V4

OData V2

OData V4

Copy

Done

Export

## Supplier Contracts

City Management and Ethics

The San Francisco Controller's Office maintains a database of contracts and payments made to Suppliers (vendors, contractors and grantees). The Supplier Contracts shown here include all fully executed, expenditure-only contracts, including City contracts for commodities, professional and general services, and construction from fiscal year 2018 forward, based upon the contracting departments' inputs. This data set includes both departmental and citywide contracts.

This data is presented on the Supplier Contracts report hosted at <http://openbook.sfgov.org>, and is also available in CSV format, which lists summary data by contract. We have removed sensitive contracts and information from this data in order to balance disclosure requirements and protected/confidential data. For example, we have removed contracts related to certain legal proceedings that are exempt from disclosure. New data is added on a weekly basis.

Revenue contracts, including concessions and rental income contracts, are not included in this data set; they are tracked in departmental subsystems and currently are not available in SF Open Book. For more information about Revenue Contracts, please contact the respective City Department that awards the contract, e.g. for Airport Concession Contracts, contact the San Francisco Airport Commission which maintains these records.

City Department spending may occur three ways: 1) from Contract to Purchase Order (i.e. a PO with an accounting Encumbrance) to Payment (i.e. an accounting Voucher), AKA On-Contract spending, 2) direct-to-Purchase Order (no contract, only a PO agreement and accounting Encumbrance) to Payment, and 3) Direct Voucher Payment (for limited one-time, non-recurring payments, e.g. a membership or a subscription). Therefore, it is helpful to use both the Supplier Contracts and Supplier Payments reports on SFOpenBook, as well as on DataSF.

The data included in the Supplier Contracts dataset reflects supplier expenditure contracts that were awarded by City Departments after 7/1/2017, the date the City & County of San Francisco implemented the PeopleSoft Financial & Procurement System, as well as the remaining not-to-exceed contract authority for all supplier expenditure contracts that were still active along with their associated purchase order (PO) available, unexpended balances as of 7/1/2017. For partially used contract authority, the Contract Award Amount only includes the portion that was unutilized and available as of 7/1/2017, unless the Contract Award Amount was updated by the department after July 1, 2017. Contracts that were expired before 7/1/2017 as well as contracts that had no remaining contracting authority from which to issue new purchase orders were not converted or loaded into PeopleSoft. For information requests regarding the latter as well as for the portion of contract of authority used prior to 7/1/2017 for otherwise unexpired contract balances that were converted and still active as of 7/1/2017, please contact the City department(s) that issued the contract.

Last UpdatedDecember 21, 2026

## About this Dataset

Updated
:   December 21, 2026

Data Last Updated
:   December 21, 2026

Metadata Last Updated
:   December 21, 2026

Date Created
:   February 20, 2020

---

Views
:   35.8K

Downloads
:   35.6K

---

Data Provided by
:   (none)

Dataset Owner
:   OpenData

### Topics

|  |  |
| --- | --- |
| Category | City Management and Ethics |
| Tags | [supplier](/browse?tags=supplier), [vendor](/browse?tags=vendor), [contract](/browse?tags=contract), [procurement](/browse?tags=procurement), [purchasing](/browse?tags=purchasing), [subcontractor](/browse?tags=subcontractor), [project team](/browse?tags=project%20team), [prime contractor](/browse?tags=prime%20contractor), [award](/browse?tags=award) |

### Licensing and Attribution

|  |  |
| --- | --- |
| License | [Open Data Commons Public Domain Dedication and License](http://opendatacommons.org/licenses/pddl/1.0/) |

Show MoreShow Less

Show MoreShow Less

## What's in this Dataset?

## Columns (21)

| Column Name | Description | API Field Name | Data Type |
| --- | --- | --- | --- |
| Contract Number | A unique number assigned to the contract   Read more | contract\_no | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| Contract Title | The general description of goods or services provided   Read more | contract\_title | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| Term Start Date | The start date of the contract term   Read more | term\_start\_date | [Floating Timestamp](https://dev.socrata.com/docs/datatypes/floating_timestamp.html) |
| Term End Date | The expiration date of the contract term   Read more | term\_end\_date | [Floating Timestamp](https://dev.socrata.com/docs/datatypes/floating_timestamp.html) |
| Contract Type | The type of contract   Read more | contract\_type | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| Purchasing Authority | The City legal or statutory authority permitting the contract   Read more | purchasing\_authority | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| Sole Source | Indicates whether the purchasing authority of the contract permits sole source purchases   Read more | sole\_source\_flg | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| Department Code | The three-digit code of the City department entering into the contract   Read more | department\_code | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| Department | The name of the City department entering into the contract   Read more | department | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| Supplier Name (Prime Contractor) | The name of the prime contractor responsible for the contract   Read more | prime\_contractor | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| Supplier Name | The name of the prime contractor, subcontractor, or jont venture constituent performing work on the contract   Read more | project\_team\_supplier | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| project\_team\_lbe\_status | Read more | project\_team\_lbe\_status | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| Non-Profit | Indicates whether the supplier has been certified as a non-profit entity   Read more | non\_profit | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| Supplier Type | The type of supplier (prime contractor, subcontractor, or jont venture constituent) performing work on the contract   Read more | project\_team\_constituent | [Text](https://dev.socrata.com/docs/datatypes/text.html) |
| Scope of Work | The type of good or service provided by the project team member   Read more | scope\_of\_work | [Text](https://dev.socrata.com/docs/datatypes/text.html) |

Rows per page:

15

5152550100

1-15 of 21

Go to the previous page

1-15 of 21

Go to the next page

## Dataset Changelog

Show restore points only

PreviousNext

![](https://cdn.forge.tylertech.com/v1/images/spot-hero/general-empty-state-spot-hero.svg)

No related content.

Content built off this asset will live here.

Create a visualization

## Open this dataset in Carto?

Your browser will be redirected to Carto, would you like to proceed?

Note that Carto has a file size limit of 150MB or 500,000 rows.

Learn about more external integrations at
<https://support.socrata.com/hc/en-us/articles/115010730868>

CloseOpen

## Open this dataset in Plot.ly?

Your browser will be redirected to Plot.ly, would you like to proceed?

Note that Plot.ly has a file size limit of 5MB.

Learn about more external integrations at
<https://support.socrata.com/hc/en-us/articles/115010730868>

CloseOpen

## Send a Message to the Owner of this Dataset

Send a short message to the dataset owner to ask a question, make a comment, or point out something about the data.

Subject

Message

Your Email(Your email address will be shared with the dataset owner so they can get back to you)

CancelSend

# Manage Featured Content

## Featured Content

What would you like people to see when they first view this dataset? Promote up to 3 Socrata assets that use this data, or choose to feature any relevant external resources. Think of this section as the face of your data.

Add...

Add...

Add...

Done
