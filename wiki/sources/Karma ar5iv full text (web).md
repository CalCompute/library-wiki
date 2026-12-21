---
title: Karma ar5iv full text (web)
type: source
created: 2026-12-16
updated: 2026-12-16
source_count: 1
tags: [D, resource-allocation, fairness, credits, scheduling, preprint]
elements: [D]
origin: web
tier: preprint
citable: yes, attributed
url: https://ar5iv.labs.arxiv.org/html/2305.17222
rehost: no
---

# Karma ar5iv full text (web)

## Citation

Vuppalapati, Midhul, Giannis Fikioris, Rachit Agarwal, Asaf Cidon, Anurag Khandelwal and Éva Tardos. "Karma: Resource Allocation for Dynamic Demands." arXiv preprint 2305.17222, 2023, HTML edition on ar5iv. https://ar5iv.labs.arxiv.org/html/2305.17222. Fetched 2026-12-15. Read 2026-12-16. The download is not rehosted: `.cache/web/2026-12-15 Karma ar5iv full text (web).md`.

## Bottom line

- The paper gives the full text of Karma, a resource allocation method for users whose demands change over time. The library's [Karma OSDI 23 presentation page (web)](Karma%20OSDI%2023%20presentation%20page%20%28web%29.md) has only its abstract.
- Karma gives credits to users who donate unused resources. A user spends credits to borrow resources in a later period when its demand is above its fair share.
- The authors prove Pareto efficiency, online strategy-proofness and fairness. A test on an Amazon EC2 (Elastic Compute Cloud) testbed reduces throughput disparity between users by about 2.4 times against max-min fairness.

## Background

The page is the ar5iv HTML edition of an arXiv preprint. The authors are at Cornell, Columbia and Yale. The USENIX page in the library lists the same title and authors for the OSDI 23 paper. The paper treats one elastic resource shared by many users. The authors build Karma on Jiffy, an open-source multi-tenant elastic memory system, and publish the code on GitHub.

## Key claims

- "the classical max-min fairness algorithm for resource allocation provides many desirable properties (e.g., Pareto efficiency, strategy-proofness, and fairness), but only under the strong assumption of user demands being static over time." (Abstract)
- "in each quantum, users donate their unused resources and are assigned credits when other users borrow these resources" (Abstract)
- "analysis of production workloads in §2 reveals that user demands vary by as much as 17× within minutes" (1 Introduction)
- "the ratio between the maximum and minimum throughput across all users is 7.8× with strict partitioning and 4.3× with max-min fairness, but only 1.8× for Karma." (5.1 Understanding Karma Benefits)
- "When none of the users are conformant, since no one ever donates any resources, Karma essentially reduces to strict partitioning, hence achieving low overall utilization and performance." (5.2 Karma Incentives)
- "extending Karma to handle all-or-nothing or gang-scheduling constraints which are prevalent in the context of GPU resource allocation" (7 Conclusion, as a direction for future research)

## Evidence and method

An academic systems paper. It gives proofs in an appendix. Its analysis of changing demand uses two public production workloads, from Google and Snowflake. Its tests use the public Snowflake dataset as the demand of each user of a shared cache. The test bed is an Amazon EC2 deployment of Karma on Jiffy. The tests compare Karma with strict partitioning and with max-min fairness.

Karma has one parameter, the instantaneous guarantee. The authors test it from 0 to 1.

## Limits

- The paper is an arXiv preprint. The library has no check of whether its text matches the OSDI 23 version.
- The tests use a shared memory cache. The authors name GPU scheduling and several resource types as open work.
- The paper does not name a public compute program or any California use.
