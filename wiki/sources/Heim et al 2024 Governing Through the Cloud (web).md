---
title: Heim et al 2024 Governing Through the Cloud (web)
type: source
created: 2026-11-18
updated: 2026-12-26
source_count: 1
tags: [C, D, compute-governance, compute-providers, know-your-customer, frontier-ai, cloud]
elements: [C, D]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2403.08501
rehost: yes
---

# Heim et al 2024 Governing Through the Cloud (web)

## Citation

Lennart Heim, Tim Fist, Janet Egan, Sihao Huang, Stephen Zekany, Robert Trager, Michael A. Osborne and Noa Zilberman. "Governing Through the Cloud: The Intermediary Role of Compute Providers in AI Regulation." Whitepaper, Centre for the Governance of AI (GovAI) and partners, March 2024. arXiv:2403.08501v2, March 26, 2024. License: CC BY 4.0. https://arxiv.org/pdf/2403.08501. Copy: [`raw/web/2026-11-18 Heim et al 2024 Governing Through the Cloud.md`](../../raw/web/2026-11-18%20Heim%20et%20al%202024%20Governing%20Through%20the%20Cloud.md) (original: `raw/web/2026-11-18 Heim et al 2024 Governing Through the Cloud.pdf`). Read 2026-11-18.

## Bottom line

- The paper says that compute providers should have legal obligations in AI regulation. They can act in four roles: securers, record keepers, verifiers and enforcers.
- It says that providers already hold non-confidential data that shows a workload's type and the amount of compute it uses.
- It uses U.S. Executive Order 14110 as a case study and says that the scheme needs international adoption.
- It limits the scheme to frontier AI and a small set of large customers. It says the scheme does not cover all customers or all AI risks.

## Background

The authors are at GovAI, the Center for a New American Security, the Institute for Progress, the Harvard Kennedy School and the University of Oxford. The paper is a whitepaper on arXiv, version 2 of March 26, 2024. It looks at frontier AI only. The copy holds the full paper: Sections 1 to 6, two appendices and the references. Its references include a February 2024 release of Senator Scott Wiener on legislation for large-scale AI systems in California. California's Government Operations Agency cites the paper in its November 2026 report ([GovOps AI Safety in 2026 and Beyond (web)](GovOps%20AI%20Safety%20in%202026%20and%20Beyond%20%28web%29.md)).

## Key claims

- "We argue that compute providers should have legal obligations and ethical responsibilities associated with AI development and deployment, both to provide secure infrastructure and to serve as intermediaries for AI regulation." (Abstract)
- "Compute providers can play an essential role in a regulatory ecosystem via four key capacities: as securers, safeguarding AI systems and critical infrastructure; as record keepers, enhancing visibility for policymakers; as verifiers of customer activities, ensuring oversight; and as enforcers, taking actions against rule violations." (Abstract)
- "non-confidential information, to which compute providers largely already have access, can provide two key governance-relevant properties of a computational workload" (Abstract)
- "At a minimum, providers have access to billing information and can access basic technical data on how their hardware is used." (Executive Summary, Technical Feasibility, p. 4)
- "Via Executive Order 14110 the US government is already beginning to implement recordkeeping roles for compute providers by requiring them to implement a Customer Identification Program (essentially a Know-Your-Customer (KYC) program) for foreign customers, and to report foreign customer training of highly capable models to government." (Executive Summary, Constructing an Oversight Scheme, p. 5)
- "There is currently no explicit authority that requires compute providers to stop a foreign customer training a frontier model that might be used maliciously in the future." (Section 4.1.2, p. 32)
- "Using compute providers as intermediary regulators will be most effective at addressing risks arising from large-scale AI training and deployment, rather than all AI-related risks." (Section 6, p. 40)

## Evidence and method

A policy and technical analysis, not peer-reviewed. Section 2 sets out the four roles. Section 3 reviews the data that providers collect and the tools for identity checks, workload classification and compute accounting. Table 3 maps those data to governance uses.

Section 4 uses Executive Order 14110 and the Department of Commerce's proposed rule as a case study. It also covers rules for the providers themselves, government capacity and international coordination. Section 5 lists technical and governance challenges. They include evasion by splitting a training run across providers, rules for in-house compute and equitable access for smaller actors. The copy is pdftotext output. The copy flattens superscripts, so the threshold "1020 OP/s" in Section 4.1.1 reads as 10^20.

## Limits

The paper is about frontier AI and large corporate customers. It does not discuss public research compute, state compute programs or CalCompute. It says that the international and legal parts are "not explored in detail" (Section 1.4). The authors wrote the paper while Executive Order 14110 was in force. Its threshold and rule details are those of early 2024, and the Department of Commerce rule was still a proposal.

The authors say that "being an author does not imply agreement with every claim made in the paper" (title page note). The copy keeps the PDF's line breaks and drops some hyphens, so "large-scale" reads "largescale" in places.
