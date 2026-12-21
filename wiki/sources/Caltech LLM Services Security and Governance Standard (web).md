---
title: Caltech LLM Services Security and Governance Standard (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [D, caltech, generative-ai, data-protection, security, cloud]
elements: [D]
origin: web
tier: primary
citable: yes
url: https://www.imss.caltech.edu/documents/7824/Caltech_LLM_Services_Security__Governance_Standard.pdf
rehost: no
---

# Caltech LLM Services Security and Governance Standard (web)

## Citation

California Institute of Technology (Caltech), Information Management Systems and Services (IMSS). "Caltech LLM Services Security & Governance Standards." Standard, owner: CIO and CISO (IMSS), effective March 5, 2026. https://www.imss.caltech.edu/documents/7824/Caltech_LLM_Services_Security__Governance_Standard.pdf

Not rehosted: the address is not a government host and the file has no open licence. Cached copy: `.cache/web/2026-12-20 Caltech LLM Services Security and Governance Standard.pdf`, with its Markdown copy beside it. Fetched 2026-12-20. Read 2026-12-20.

## Bottom line

- The standard sets mandatory security, privacy and governance controls for the use of large language model (LLM) services with Caltech data. It names Amazon Bedrock and Amazon SageMaker as the approved platforms.
- It bars public, consumer or unsanctioned generative AI tools for Restricted and Confidential data, unless IMSS issues an exception.
- It gives a reference architecture, minimum configuration baselines and a lifecycle with a security gate. It also sets the roles of the CIO, the chief information security officer (CISO), data owners and project teams.

## Background

IMSS runs Caltech's information technology services. The standard applies to faculty, staff, postdocs, students, contractors and service providers who use AI or LLM services with Caltech data. It has a review cadence of one year, or earlier on a major service change. Caltech's [generative AI guidance](Caltech%20generative%20AI%20guidance%20%28web%29.md) links to it.

## Key claims

- "Establish mandatory security, privacy, and governance controls for using Large Language Models (LLMs) AI tools at Caltech covering Amazon Bedrock, Amazon SageMaker, and institutionally sanctioned services" (1, Purpose)
- "Primary LLM inference for Caltech data must use Amazon Bedrock or other IMSS-approved platforms with no provider training on Caltech prompts/data." (3.1, Approved Platforms and Connectivity)
- "Public, consumer, or unsanctioned GenAI tools are prohibited for Restricted/Confidential data unless IMSS issues a specific exception with compensating controls." (3.1)
- "Human subjects / sensitive research: Requires IRB approvals and IMSS data-use review before any LLM processing." (3.3, Identity, Access and Segregation)
- "Research pilots are supported in sandbox accounts with reduced friction but must still: Use CMKs, private networking, and no provider retraining on prompts." (3.7, Research Enablement and Exceptions)
- "Exceptions require the Research Compliance Officer, CIO and CISO (or delegate) approval with compensating controls and an agreed sunset date." (3.7)
- "Security & Data Processing Addendum required for any non-AWS LLM vendor; no training on Caltech data clauses is a mandatory requirement." (3.6, Third-Party and Procurement)
- "Violations may result in access revocation, removal of workloads, and disciplinary actions per Caltech IMSS." (8, Enforcement)

## Evidence and method

This is an institution's own standard. It states rules and a reference design, and gives no data. It has a glossary and a table of roles. It has a seven-step lifecycle from intake to decommission, two sample policy snippets and a go-live checklist. It cites Amazon Web Services documentation for its claims about Bedrock and SageMaker.

## Limits

- The standard covers Caltech data and Caltech identities only. It does not cover research computing at Caltech's high performance computing center.
- It is built around one cloud provider's services. It does not discuss cost, capacity or access for researchers.
- It states no date of adoption beyond the effective date.
- The Markdown copy keeps the glossary tables and sample code as plain text.
