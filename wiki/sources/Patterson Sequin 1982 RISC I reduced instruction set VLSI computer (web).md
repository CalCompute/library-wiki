---
title: Patterson Sequin 1982 RISC I reduced instruction set VLSI computer (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, B, E, computer-architecture, risc, vlsi, uc-berkeley, darpa, history, technical-report]
elements: [A, B, E]
origin: web
tier: institutional
citable: yes
url: https://www2.eecs.berkeley.edu/Pubs/TechRpts/1982/ERL-m-82-10.pdf
rehost: no
---

# Patterson Sequin 1982 RISC I reduced instruction set VLSI computer (web)

## Citation

David A. Patterson and Carlo H. Sequin, Computer Science Division, Department of Electrical Engineering and Computer Sciences, University of California, Berkeley. "A VLSI RISC." Memorandum No. UCB/ERL M82/10, Electronics Research Laboratory, College of Engineering, University of California, Berkeley, 17 February 1982. The copyright line reads "Copyright © 1982, by the author(s)." https://www2.eecs.berkeley.edu/Pubs/TechRpts/1982/ERL-m-82-10.pdf. Read 2026-12-20.

## Bottom line

- The memorandum describes RISC I, a Reduced Instruction Set Computer that the Berkeley RISC Project designed as a very large scale integration (VLSI) chip. It argues for simple instruction sets as an alternative to Complex Instruction Set Computers (CISC).
- The authors report that overlapping register windows give RISC I its performance. They report that program length stays within a factor of two of more complex machines.
- The memorandum gives the schedule of the chip: design began on January 6, 1981, and the first silicon arrived on October 23, 1981. A footnote refers to an earlier version of the paper that appeared at a symposium on computer architecture.
- The acknowledgements name the Defense Advanced Research Projects Agency (DARPA) as a sponsor.

## Background

The Electronics Research Laboratory at Berkeley issued this report. The authors worked on the RISC Project. The text compares RISC I with the VAX-11/780, the PDP-11/70, the C/70, the Z8002 and the 68000 on 11 programs written in C. The comparison uses simulators to predict performance. The memorandum has about 21 pages and a reference list.

## Key claims

- "The simplicity of the instruction set and addressing modes allows most instructions to execute in a single machine cycle, and the simplicity of each instruction guarantees a short cycle time." (Abstract)
- "Overlapping sets of register banks that can pass parameters directly to subroutines are largely responsible for the excellent performance of RISC I." (Abstract)
- "it seems feasible to build a single-chip computer faster than the fastest minicomputers on the market today" (Abstract)
- "Some negative consequences of this complexity are increased design time, increased design errors, and inconsistent implementations." (Introduction)
- "The hypothesis is that by reducing the instruction set one can design a suitable VLSI architecture that uses the scarce resources more effectively than a CISC." (Introduction)
- "Only load and store instructions access memory; the rest operate between registers." (Introduction)
- "optimistic in that it is unlikely that students can successfully build something that fast on their first try" (Evaluation)

## Evidence and method

A university technical memorandum by the project's own leaders. The memorandum shows no peer review. It gives design rules, counts of instruction use in C and Pascal programs, layout statistics and benchmark estimates from simulators. The authors say they were still testing the first chips. The acknowledgements thank DARPA for resources that let universities attempt high-risk projects. The text of the Markdown copy comes from a scan and has errors, mainly in the conclusion and the acknowledgements.

## Limits

- The memorandum does not mention public computing, CalCompute or the statute.
- Its performance figures are estimates from simulators, not measurements of the chip.
- The abstract gives "45,000 transistor" for the chip.
- It gives no cost figure and no amount of funding. It does not describe how many students worked on the project.
