---
title: Patterson Gibson Katz 1987 Case for Redundant Arrays of Inexpensive Disks (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, B, storage, raid, uc-berkeley, nsf, history, technical-report]
elements: [A, B]
origin: web
tier: institutional
citable: yes
url: http://www2.eecs.berkeley.edu/Pubs/TechRpts/1987/Archive/CSD-87-391.pdf
rehost: no
---

# Patterson Gibson Katz 1987 Case for Redundant Arrays of Inexpensive Disks (web)

## Citation

David A. Patterson, Garth Gibson and Randy H. Katz, Computer Science Division, Department of Electrical Engineering and Computer Sciences, University of California, Berkeley. "A Case for Redundant Arrays of Inexpensive Disks (RAID)." Technical report CSD-87-391 (the number comes from the file name in the address). The row that queued the file gives December 1987; the first page of the text prints no date. http://www2.eecs.berkeley.edu/Pubs/TechRpts/1987/Archive/CSD-87-391.pdf. Read 2026-12-20.

## Bottom line

- The report argues for disk arrays built from inexpensive personal computer disks. It compares them with one large expensive disk on price per megabyte, input and output (I/O) rate, power and volume.
- It says an array of such disks fails too often without redundancy. It proposes five levels of redundant arrays and compares them for supercomputer and transaction-processing loads.
- It names the National Science Foundation (NSF) as sponsor. The grant number is incomplete in the scan ("MIP-87---").

## Background

The report comes from the Computer Science Division at Berkeley. Its Table I compares the IBM 3380, the Fujitsu M2361A "Super Eagle" and the Conner Peripherals CP 3100 disk. The report notes that some CP 3100 numbers "are based on speculation". The text of the Markdown copy comes from a scan and has errors, mainly in tables, figures and equations.

## Key claims

- "Increasing performance of CPUs and memories will be squandered if not matched by a similar performance increase in" I/O. (Abstract; the scan prints "IlIO")
- "offers an attractive alternative to SLED, promising improvements of an order of magnitude in performance, reliability, power consumption, and scalability." (Abstract, on RAID; SLED is the Single Large Expensive Disk)
- "the raw seek time only improved at a rate of 7% per year." (1. Background)
- "the MTTF of 100 CP 3100 disks is 30,000/100 = 300 hours, or less than 2 weeks." (5. And Now The Bad News: Reliability; MTTF is mean time to failure)
- "Without fault tolerance, large arrays of inexpensive disks are too unreliable to be useful." (5. And Now The Bad News: Reliability)
- "Our acronym for these Redundant Arrays of Inexpensive Disks is RAID." (6. A Better Solution)
- "This work was supported by the National Science Foundation under grant # MIP-87---." (Acknowledgements)

## Evidence and method

A university technical report by its authors. It shows no peer review. It uses vendor specifications and the authors' own estimates. It assumes that failures are exponential and independent. Its tables compare cost and performance for the five RAID levels.

## Limits

- The report does not mention public computing, CalCompute or the statute.
- Its numbers for the CP 3100 are partly estimates, as the report says.
- It leaves cabling, packaging and a full transaction-processing system out of scope.
- The scan text has errors. Check a figure against the original PDF.
