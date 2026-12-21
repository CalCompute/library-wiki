---
title: Moritz et al 2018 OSDI Ray (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, osdi, distributed-computing, reinforcement-learning, open-source, uc-berkeley, software]
elements: [A]
origin: web
tier: peer-reviewed
citable: yes
url: https://www.usenix.org/system/files/osdi18-moritz.pdf
rehost: no
---

# Moritz et al 2018 OSDI Ray (web)

## Citation

Philipp Moritz, Robert Nishihara, Stephanie Wang, Alexey Tumanov, Richard Liaw, Eric Liang, Melih Elibol, Zongheng Yang, William Paul, Michael I. Jordan and Ion Stoica, University of California, Berkeley. "Ray: A Distributed Framework for Emerging AI Applications." 13th USENIX Symposium on Operating Systems Design and Implementation (OSDI '18), October 8-10, 2018, Carlsbad, CA, USA, pages 561-577. USENIX Association. ISBN 978-1-939133-08-3. The title page gives the venue record: https://www.usenix.org/conference/osdi18/presentation/nishihara. File: https://www.usenix.org/system/files/osdi18-moritz.pdf. The file gives no DOI. Not rehosted: the download stays in `.cache/`. Read 2026-12-20.

## Bottom line

- The paper presents Ray, a distributed system for artificial intelligence (AI) applications that learn from continuous interaction with an environment. These applications use reinforcement learning (RL).
- The authors say that systems built for big data or for supervised learning fall short of what RL needs. They report scaling beyond 1.8 million tasks per second.
- The paper says Ray is an open source project that the University of California, Berkeley develops. The code is about 40,000 lines, 72 percent of it in C++.

## Background

The library also holds a preprint of this paper: [Moritz et al 2017 Ray distributed framework for emerging AI applications arXiv (web)](Moritz%20et%20al%202017%20Ray%20distributed%20framework%20for%20emerging%20AI%20applications%20arXiv%20%28web%29.md). This page is the conference version. USENIX Association publishes the proceedings and sponsors open access to them. Ray runs tasks, which are stateless functions, and actors, which keep state. A global control store and a bottom-up distributed scheduler place the work on a cluster. The paper compares Ray with specialized systems for RL training, serving and simulation.

## Key claims

- "Ray implements a unified interface that can express both task-parallel and actor-based computations, supported by a single dynamic execution engine." (Abstract, p. 561)
- "In our experiments, we demonstrate scaling beyond 1.8 million tasks per second and better performance than existing specialized systems for several challenging reinforcement learning applications." (Abstract, p. 561)
- "researchers and practitioners today build one-off systems for specialized RL applications" (1 Introduction, p. 562)
- "This approach imposes a massive systems engineering burden on the development of distributed applications by essentially pushing standard systems challenges like scheduling, fault tolerance, and data movement onto each application." (1 Introduction, p. 562)
- "Ray exceeds 1 million tasks per second throughput at 60 nodes and continues to scale linearly beyond 1.8 million tasks per second at 100 nodes." (5.1 Microbenchmarks, p. 569)
- "Ray’s ability to handle resource heterogeneity also decreased PPO’s cost by a factor of 4.5 [4], since CPU-only tasks can be scheduled on cheaper high-CPU instances." (5.3.2 Proximal Policy Optimization, p. 572)
- "Since we released Ray roughly one year ago, several hundreds of people have used it and several companies are running it in production." (7 Discussion and Experiences, p. 574)

## Evidence and method

A systems paper with experiments by the authors. The paper states: "All experiments were run on Amazon Web Services." (5 Evaluation, p. 568). Unless it says otherwise, the tests used m4.16xlarge CPU instances and p3.16xlarge GPU instances. It compares Ray with other systems on microbenchmarks and on RL workloads.

The paper gives the size of the code: "The implementation comprises ≈ 40K lines of code (LoC), 72% in C++ for the system layer, 28% in Python for the application layer." (4 Architecture, Implementation, p. 567)

The paper thanks "our anonymous reviewers and our shepherd, Miguel Castro" (9 Acknowledgments, p. 574). The funding line reads: "This research is supported in part by NSF CISE Expeditions Award CCF-1730628 and gifts from Alibaba, Amazon Web Services, Ant Financial, Arm, CapitalOne, Ericsson, Facebook, Google, Huawei, Intel, Microsoft, Scotiabank, Splunk and VMware". Some of these companies sell cloud services or chips.

## Limits

- The paper says what Ray does not replace: "Ray is not a substitute for generic data-parallel frameworks, such as Spark [64], as it currently lacks the rich functionality and APIs (e.g., straggler mitigation, query optimization) that these frameworks provide." (1 Introduction, p. 562)
- Its cost figure covers one workload, PPO, on rented AWS instances. It gives no price list.
- It reports speed and scale. It does not report energy use.
- It describes Ray as of 2018. Later changes to Ray are not in it.
- The Markdown copy of this PDF has lost some spaces between words and mixes the two text columns. The quotations come from the text of the original PDF.
