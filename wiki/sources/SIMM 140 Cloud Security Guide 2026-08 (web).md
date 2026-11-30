---
title: SIMM 140 Cloud Security Guide 2026-08 (web)
type: source
created: 2026-11-29
updated: 2026-11-29
source_count: 1
tags: [C, D, cdt, simm, information-security, cloud, state-government, shared-responsibility]
elements: [C, D]
origin: web
tier: primary
citable: yes
url: https://www.cdt.ca.gov/wp-content/uploads/policy/simm/SIMM-140-Cloud-Security-Guide.pdf
rehost: yes
---

# SIMM 140 Cloud Security Guide 2026-08 (web)

## Citation

California Department of Technology (CDT), Office of Information Security (OIS). "Cloud Security Guide." Statewide Information Management Manual (SIMM) Section 140, version 1.3, August 2026. https://www.cdt.ca.gov/wp-content/uploads/policy/simm/SIMM-140-Cloud-Security-Guide.pdf. Copy: [`raw/web/2026-11-29 SIMM 140 Cloud Security Guide 2026-08.md`](../../raw/web/2026-11-29%20SIMM%20140%20Cloud%20Security%20Guide%202026-08.md) (original: `.pdf` beside it). Fetched 2026-11-29. Read 2026-11-29.

## Bottom line

- SIMM 140 gives state entities guidance on how to secure cloud services. It supplements SIMM 5315-B, the Cloud Security Standard.
- It sorts its controls by the functions of the NIST Cybersecurity Framework (identify, protect, detect, respond, recover). It also gives reference architectures, one of them on AWS, and guidance on containers and continuous security.
- The cloud provider is responsible for the security "of the cloud". The state entity is responsible for the security "in the cloud", and stays responsible for its choice and configuration of services.

## Background

CDT's Office of Information Security writes the SIMM 5300 series and related guides under Government Code section 11549.3. OIS first released SIMM 140 in August 2020. Version 1.3, of August 2026, says that continuous monitoring must comply with SIMM 5335-B. The guide uses examples from AWS, Microsoft Azure, IBM GovCloud, Oracle Cloud and Google Cloud Platform.

## Key claims

- "This guide applies to all California State Entities as defined in SAM 5300.4." (Legal Authority, p. 3)
- "This guide is intended to supplement SIMM 5315-B, Cloud Security Standard, by providing supporting implementation guidance." (Purpose, p. 3)
- "This should not be construed as an endorsement of any vendor." (Introduction, p. 3)
- "Broadly, the cloud provider is responsible for “security of the cloud,” while the customer is responsible for “security in the cloud.” Even with this shared responsibility, state agencies/entities remain ultimately responsible for selecting and configuring cloud services commensurate with risk tolerance and regulatory requirements." (Introduction, p. 4)
- "For example, since you do not physically control network and storage devices in the cloud, you should always protect data by encrypting it in transit and at rest." (Introduction, p. 4)
- "Clarified that continuous monitoring must be compliant with SIMM 5335-B." (Document History, v1.3, August 2026)

## Evidence and method

This is a state guide with technical controls. It gives control lists, reference architectures and a table of shared responsibilities. It gives no data on how state entities use cloud services.

## Limits

- The guide is guidance that supports a standard. The binding rules are in the State Administrative Manual (SAM) and SIMM 5315-B.
- A state agency not under the direct authority of the Governor can adopt the guide voluntarily and stop using it at any time (Legal Authority).
- It does not cover GPU compute or AI workloads by name.
