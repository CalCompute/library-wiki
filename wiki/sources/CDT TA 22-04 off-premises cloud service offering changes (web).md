---
title: CDT TA 22-04 off-premises cloud service offering changes (web)
type: source
created: 2026-12-23
updated: 2026-12-23
source_count: 1
tags: [B, F, cdt, tech-alert, off-premises-cloud, fedramp, aws, azure, oracle-cloud, reseller, state-government]
elements: [B, F]
origin: web
tier: primary
citable: yes
url: https://cdt.ca.gov/wp-content/uploads/2022/08/TA-22-04-Cloud-Service-Offering-Changes-2.pdf
rehost: yes
---

# CDT TA 22-04 off-premises cloud service offering changes (web)

## Citation

California Department of Technology (CDT). "TA 22-04: Changes to Off-Premises Cloud Service Offerings." Tech Alert, issued Aug. 8, 2022, effective July 1, 2022. 2 pages. https://cdt.ca.gov/wp-content/uploads/2022/08/TA-22-04-Cloud-Service-Offering-Changes-2.pdf. Fetched 2026-12-22. Read 2026-12-23. Copy: [`raw/web/2026-12-22 CDT TA 22-04 off-premises cloud service offering changes.md`](../../raw/web/2026-12-22%20CDT%20TA%2022-04%20off-premises%20cloud%20service%20offering%20changes.md) (original: `.pdf` beside it).

## Bottom line

- CDT lists the cloud providers and resellers that it offered to state customers from July 1, 2022. AWS came through Rackspace US, Inc. Azure came through Dell Marketing LP. Oracle Cloud Infrastructure (OCI) came through Mythics. Google Cloud Platform (GCP) is "TBD".
- The alert gives each offering's rate as a net discount or net premium against the provider's price, with CDT's administrative fee included. The rates run from a 9.57% net discount to a 0.43% net premium.
- A customer asks its CDT Account Lead for vendor contacts, then submits an "Off-Premises Cloud Services" case in the CDT IT Services Portal.

## Background

CDT is the California state agency for information technology. A Tech Alert is a notice that CDT sends to its customers. This one tells customers that three vendor contracts expired on June 14, 2022. It says CDT moved two providers to new resellers. The Federal Risk and Authorization Management Program (FedRAMP) rates a cloud service as Moderate or High. The alert gives a contract number for each reseller line.

## Key claims

- "The California Department of Technology (CDT) vendor contracts for MIS GovPoint, ORock, and IBM have expired as of June 14, 2022, and will not be renewed." (Overview)
- "The selection of data centers through the cloud provider’s portal should be limited to those within the continental United States." (Overview)
- "These discount or premium rates factor in the CDT administrative fee." (Cost)
- "CDT will invoice customers in arrears; monthly for AWS, and quarterly for Azure and Oracle OCI." (Cost)
- "After CDT receives the approved case, the Cloud Support Team will provision your account, provide log-in instructions, and set up user access." (Request and Process)

The Overview table gives these contract lines:

| Provider | FedRAMP rating | Reseller | Contract ID |
| --- | --- | --- | --- |
| AWS | Moderate | Rackspace US, Inc. | 20-14328 |
| AWS | High | Rackspace US, Inc. | 20-14327 |
| Microsoft Azure | Moderate | Dell Marketing LP | 20-14312 |
| Microsoft Azure | High | Dell Marketing LP | 20-14311 |
| Oracle Cloud Infrastructure | Moderate | Mythics | 20-14309 |
| Oracle Cloud Infrastructure | High | Mythics | 20-14308 |

The Cost table gives these rates:

| Provider and rating | Standard | Reserved |
| --- | --- | --- |
| AWS, Moderate | 6.92% net discount | 6.92% net discount |
| AWS, High | 6.92% net discount | 6.92% net discount |
| Azure, Moderate | 9.57% net discount | 0.43% net premium |
| Azure, High | 6.57% net discount | 0.43% net premium |
| OCI, High | 0.08% net premium | not listed |

## Evidence and method

A two-page customer notice from the department that sells the service. It gives contract numbers, rates and a request route. It gives no contract text and no price list.

## Limits

- The Cost table has no row for OCI at the Moderate rating, although the Overview table lists a Moderate contract (20-14309). The alert does not say why.
- The alert does not say the base price that each rate applies to. It gives no GPU or AI service prices.
- GCP has no reseller, contract number, rating, rate or billing cycle yet. The alert says all are "TBD".
- The alert names no region of a provider and does not mention AI, GPUs or CalCompute.
- The alert gives a phone number and a contact route for CDT. This page does not repeat them.
