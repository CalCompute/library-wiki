---
title: Karma OSDI 23 presentation page (web)
type: source
created: 2026-12-15
updated: 2026-12-15
source_count: 1
tags: [D, resource-allocation, fairness, credits, scheduling, osdi]
elements: [D]
origin: web
tier: peer-reviewed
citable: yes
url: https://www.usenix.org/conference/osdi23/presentation/vuppalapati
rehost: no
---

# Karma OSDI 23 presentation page (web)

## Citation

Vuppalapati, Midhul, Giannis Fikioris, Rachit Agarwal, Asaf Cidon, Anurag Khandelwal and Éva Tardos. "Karma: Resource Allocation for Dynamic Demands." 17th USENIX Symposium on Operating Systems Design and Implementation (OSDI 23), Boston, July 2023, pages 645 to 662. USENIX Association. https://www.usenix.org/conference/osdi23/presentation/vuppalapati. Fetched 2026-12-15. Read 2026-12-15. The download is not rehosted.

## Bottom line

- The paper presents Karma, a resource allocation method for users whose demands change over time. Karma extends max-min fairness.
- In Karma, users donate unused resources. They earn credits when other users borrow those resources. The authors prove it is Pareto efficient, strategy-proof online and fair.
- Tests on production workloads show Karma reduces differences in performance between users while it keeps system performance.

## Background

The page is the USENIX record of a conference paper. It gives the abstract, the authors and their universities (Cornell, Columbia and Yale), a BibTeX entry, and links to the paper, slides and video. USENIX publishes the paper as open access.

## Key claims

- "The classical max-min fairness algorithm for resource allocation provides many desirable properties, e.g., Pareto efficiency, strategy-proofness and fairness." (Abstract)
- "We present Karma, a generalization of max-min fairness for dynamic user demands." (Abstract)
- "in each quantum, users donate their unused resources and are assigned credits when other users borrow these resources" (Abstract)
- "We prove theoretically that Karma guarantees Pareto efficiency, online strategy-proofness, and optimal fairness for dynamic user demands (without future knowledge of user demands)." (Abstract)
- "Karma is able to reduce disparity in performance across users to a bare minimum while maintaining Pareto-optimal system-wide performance." (Abstract)

## Evidence and method

A peer-reviewed systems paper. The page gives its abstract only. The abstract reports a proof and tests over production workloads.

## Limits

- This copy has the abstract page, not the paper. The workloads, results and a link to the PDF are not read.
- The paper is general. It does not name a public compute program or any California use.
