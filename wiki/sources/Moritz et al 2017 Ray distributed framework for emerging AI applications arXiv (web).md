---
title: Moritz et al 2017 Ray distributed framework for emerging AI applications arXiv (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, preprint, arxiv, distributed-computing, reinforcement-learning, open-source, uc-berkeley, software]
elements: [A]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/1712.05889
rehost: no
---

# Moritz et al 2017 Ray distributed framework for emerging AI applications arXiv (web)

## Citation

Philipp Moritz, Robert Nishihara, Stephanie Wang, Alexey Tumanov, Richard Liaw, Eric Liang, Melih Elibol, Zongheng Yang, William Paul, Michael I. Jordan and Ion Stoica, University of California, Berkeley. "Ray: A Distributed Framework for Emerging AI Applications." arXiv:1712.05889v2 [cs.DC], 30 Sep 2018 (first posted 2017-12-15). Preprint, not peer reviewed (version 2 of the arXiv copy). https://arxiv.org/pdf/1712.05889. Read 2026-12-20.

## Bottom line

- The paper presents Ray, a distributed computing system for artificial intelligence (AI) applications that learn from continuous interaction with an environment. These applications use reinforcement learning (RL).
- The authors say that existing systems for big data or for supervised learning do not meet the needs of RL. They report that Ray scales beyond 1.8 million tasks per second.
- The paper says Ray is an open source project that the University of California, Berkeley, develops. The code is about 40,000 lines, mostly in C++.

## Background

This is the full text of version 2 of the paper, as the arXiv server holds it. It is a systems paper from Berkeley's computer science group. Ray runs tasks, which are stateless functions, and actors, which keep state. A global control store and a bottom-up scheduler place the work on a cluster. The paper compares Ray with specialized systems for RL training, serving and simulation.

## Key claims

- "Ray implements a unified interface that can express both task-parallel and actor-based computations, supported by a single dynamic execution engine." (Abstract)
- "In our experiments, we demonstrate scaling beyond 1.8 million tasks per second and better performance than existing specialized systems for several challenging reinforcement learning applications." (Abstract)
- "These frameworks often leverage specialized hardware (e.g., GPUs and TPUs), with the goal of reducing training time in a batch setting." (1 Introduction)
- "researchers and practitioners today build one-off systems for specialized RL applications" (1 Introduction)
- "This approach imposes a massive systems engineering burden on the development of distributed applications by essentially pushing standard systems challenges like scheduling, fault tolerance, and data movement onto each application." (1 Introduction)
- "This research is supported in part by NSF CISE Expeditions Award CCF-1730628 and gifts from Alibaba, Amazon Web Services, Ant Financial, Arm, CapitalOne, Ericsson, Facebook, Google, Huawei, Intel, Microsoft, Scotiabank, Splunk and VMware" (Acknowledgments)

## Evidence and method

A systems paper with experiments by the authors. The paper states that all experiments ran on Amazon Web Services. Unless it says otherwise, they used m4.16xlarge CPU instances and p3.16xlarge GPU instances. It compares Ray with other systems on microbenchmarks and on RL workloads.

The funding line names the National Science Foundation (NSF) and many companies. Some of these sell cloud services or chips, so they gain from wider use of this kind of system. The arXiv copy is not peer reviewed. The paper does not state a venue. The library also holds the conference version: [Moritz et al 2018 OSDI Ray (web)](Moritz%20et%20al%202018%20OSDI%20Ray%20%28web%29.md).

## Limits

- The paper does not mention public computing, CalCompute or the statute.
- It gives no cost figures for the cloud instances that it used.
- It reports speed and scale, not energy use, user access or governance of a cluster.
- It is a 2018 version. Later changes to Ray are not in it.
- The Markdown copy of this PDF mixes the two text columns. The quotations come from the text of the original PDF.
