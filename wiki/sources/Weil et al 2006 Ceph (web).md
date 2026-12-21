---
title: Weil et al 2006 Ceph (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, B, storage, file-system, uc-santa-cruz, doe, history]
elements: [A, B]
origin: web
tier: peer-reviewed
citable: yes
url: https://www.usenix.org/legacy/event/osdi06/tech/full_papers/weil/weil.pdf
rehost: no
---

# Weil et al 2006 Ceph (web)

## Citation

Sage A. Weil, Scott A. Brandt, Ethan L. Miller, Darrell D. E. Long and Carlos Maltzahn, University of California, Santa Cruz. "Ceph: A Scalable, High-Performance Distributed File System." In Proceedings of the 7th USENIX Symposium on Operating Systems Design and Implementation (OSDI '06), USENIX Association, 2006, starting at page 307. https://www.usenix.org/legacy/event/osdi06/tech/full_papers/weil/weil.pdf. Read 2026-12-20 (file fetched 2026-12-20).

## Bottom line

- The paper presents Ceph, a distributed file system from UC Santa Cruz. It replaces file allocation tables with a data placement function called CRUSH and spreads metadata work over a cluster of servers.
- The authors report a test with 128 metadata servers that serves more than 250,000 metadata operations per second. They run the test on a Lawrence Livermore National Laboratory cluster.
- The work ran under a U.S. Department of Energy contract held by the University of California for Lawrence Livermore National Laboratory. Three national laboratories funded part of it. The code is open (LGPL).

## Background

The authors list the University of California, Santa Cruz. The paper appeared in the proceedings of OSDI, a USENIX symposium. The acknowledgments thank "Chandu Thekkath (our shepherd), the anonymous reviewers", which shows review. The tests used a 430-node partition of the "alc" Linux cluster at Lawrence Livermore National Laboratory (LLNL). The authors thank IBM for the donation of a 32-node cluster, and the National Science Foundation, "which paid for the switch upgrade".

## Key claims

- "We have developed Ceph, a distributed file system that provides excellent performance, reliability, and scalability." (Abstract)
- "Our architecture is based on the assumption that systems at the petabyte scale are inherently dynamic: large systems are inevitably built incrementally, node failures are the norm rather than the exception, and the quality and character of workloads are constantly shifting over time." (1 Introduction)
- "We evaluate metadata scalability using a 430 node partition of the alc Linux cluster at Lawrence Livermore National Laboratory (LLNL)." (6.2.3 Metadata Scaling)
- "Despite imperfect linear scaling, a 128-node MDS cluster running our prototype can service more than a quarter million metadata operations per second (128 nodes at 2000 ops/sec)." (6.2.3 Metadata Scaling; MDS is a metadata server)
- "Ceph is licensed under the LGPL and is available at http://ceph.sourceforge.net/." (10 Conclusions)
- "This work was performed under the auspices of the U.S. Department of Energy by the University of California, Lawrence Livermore National Laboratory under Contract W-7405-Eng-48." (Acknowledgments)
- "Research was funded in part by the Lawrence Livermore, Los Alamos, and Sandia National Laboratories." (Acknowledgments)

## Evidence and method

A systems paper by the designers of the system. It describes the architecture and reports measurements of a prototype. It compares Ceph with other file systems in a related work section. It gives no dollar figures.

## Limits

- The paper does not mention public computing, CalCompute or the statute.
- The measurements are from a prototype in 2006. The paper does not report a production site.
- The authors built and tested the system themselves. No independent test is in the paper.
- The Markdown copy comes from a two-column PDF and has broken line joins in tables. Read figures in the original PDF.
