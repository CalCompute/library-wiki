---
title: Zaharia et al 2012 NSDI Resilient Distributed Datasets (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, nsdi, distributed-computing, in-memory, spark, open-source, uc-berkeley, software]
elements: [A]
origin: web
tier: peer-reviewed
citable: yes
url: https://www.usenix.org/system/files/conference/nsdi12/nsdi12-final138.pdf
rehost: no
---

# Zaharia et al 2012 NSDI Resilient Distributed Datasets (web)

## Citation

Matei Zaharia, Mosharaf Chowdhury, Tathagata Das, Ankur Dave, Justin Ma, Murphy McCauley, Michael J. Franklin, Scott Shenker and Ion Stoica, University of California, Berkeley. "Resilient Distributed Datasets: A Fault-Tolerant Abstraction for In-Memory Cluster Computing." 9th USENIX Symposium on Networked Systems Design and Implementation (NSDI '12), San Jose, CA, April 2012, pages 15-28. USENIX Association. ISBN 978-931971-92-8. Venue record, which gives the venue, the pages and the awards: https://www.usenix.org/conference/nsdi12/technical-sessions/presentation/zaharia. File (14 pages, author's final version): https://www.usenix.org/system/files/conference/nsdi12/nsdi12-final138.pdf. Neither gives a DOI. Not rehosted: the downloads stay in `.cache/`. Read 2026-12-20.

## Bottom line

- The paper presents resilient distributed datasets (RDDs), a way to run in-memory computations on a cluster and recover from node failures. It implements them in a system called Spark.
- The authors report that Spark is up to 20 times faster than Hadoop for iterative applications. They report 5 to 7 second latency to scan a 1 TB dataset interactively.
- The venue record marks the paper as "Awarded Best Paper!" and "Awarded Community Award Honorable Mention!".

## Background

The paper comes from the University of California, Berkeley. The venue record and the paper are one work. This page uses the paper for its content and the venue record for the venue, the pages and the awards. RDDs keep a record of the transformations that built a dataset, called its lineage. A lost partition is rebuilt from that lineage, not from a stored copy. The paper says Spark is open source.

## Key claims

- "We present Resilient Distributed Datasets (RDDs), a distributed memory abstraction that lets programmers perform in-memory computations on large clusters in a fault-tolerant manner." (Abstract)
- "In both cases, keeping data in memory can improve performance by an order of magnitude." (Abstract)
- "We have implemented RDDs in a system called Spark, which is being used for research and production applications at UC Berkeley and several companies." (1 Introduction)
- "We show that Spark is up to 20× faster than Hadoop for iterative applications, speeds up a real-world data analytics report by 40×, and can be used interactively to scan a 1 TB dataset with 5–7s latency." (1 Introduction)
- "RDDs would be less suitable for applications that make asynchronous fine-grained updates to shared state, such as a storage system for a web application or an incremental web crawler." (2.4 Applications Not Suitable for RDDs)
- "We have open sourced Spark at spark-project.org as a vehicle for scalable data analysis and systems research." (9 Conclusion)

## Evidence and method

A systems paper with experiments by the authors. The paper states: "Unless otherwise noted, our tests used m1.xlarge EC2 nodes with 4 cores and 15 GB of RAM." (6 Evaluation). It compares Spark with Hadoop on machine learning and graph applications, tests recovery from node failure, and reports user applications. It thanks "our shepherd, Ed Nightingale, and our reviewers" (Acknowledgements).

The funding line reads: "This research was supported in part by Berkeley AMP Lab sponsors Google, SAP, Amazon Web Services, Cloudera, Huawei, IBM, Intel, Microsoft, NEC, NetApp and VMWare, by DARPA (contract #FA8650-11-C-7136), by a Google PhD Fellowship, and by the Natural Sciences and Engineering Research Council of Canada." (Acknowledgements). Some of these sponsors sell cloud services, chips or data software.

## Limits

- The paper covers batch analytics. It leaves "asynchronous applications to specialized systems" (2.4).
- It gives no cost figures for the EC2 nodes that it used, and it reports no energy use.
- It describes Spark as of 2012. Later versions of Spark are not in it.
- The venue record spells one author "McCauly". The paper prints "McCauley". This page uses the paper's spelling.
- The Markdown copy of this PDF has lost some spaces between words. The quotations come from the text of the original PDF.
