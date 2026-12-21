---
title: Sada et al 2025 Serving LLMs in HPC clusters arXiv preprint (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, B, nrp, sdsc, qualcomm, a100, inference, energy-efficiency, arxiv, benchmark]
elements: [A, B]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2507.00418v3
rehost: no
---

# Sada et al 2025 Serving LLMs in HPC clusters arXiv preprint (web)

## Citation

Mohammad Firas Sada, John J. Graham, Elham E. Khoda, Mahidhar Tatineni, Dmitry Mishin, Rajesh K. Gupta, Rick Wagner, Larry Smarr, Thomas A. DeFanti and Frank Würthwein. "Serving LLMs in HPC Clusters: A Comparative Study of Qualcomm Cloud AI 100 Ultra and NVIDIA Data Center GPUs." arXiv:2507.00418v3 [cs.DC], 28 Oct 2025 (preprint, not peer reviewed; version 3). https://arxiv.org/pdf/2507.00418v3. The preprint gives no DOI. Copy: `.cache/web/2026-12-20 Sada et al Serving LLMs in HPC clusters arXiv.md` (not rehosted). Fetched 2026-12-20. Read 2026-12-20.

## Bottom line

- The preprint compares the Qualcomm Cloud AI 100 Ultra (QAic) with NVIDIA A100 GPUs. It serves 12 open language models on the National Research Platform (NRP).
- It reports that QAic uses far less power for the configurations tested. For one 70 billion parameter model it gives 148 W on one card against 2,983 W on 8 A100 GPUs.
- It also reports that the A100 gives higher throughput on most models.

## Background

All authors are at the University of California, San Diego. The test hardware is on the NRP. The paper describes the NRP as a federated Kubernetes system. It says the QAic cards sit in one node at the San Diego Supercomputer Center (SDSC). The acknowledgements name NSF support for the COSMOS system at SDSC. They also list NSF awards ACI-1541349 and CNS-2100237. The library has pages for awards with those numbers: [NSF award 1541349 Pacific Research Platform API record (web)](NSF%20award%201541349%20Pacific%20Research%20Platform%20API%20record%20%28web%29.md) and [NSF award 2100237 CHASE-CI API record (web)](NSF%20award%202100237%20CHASE-CI%20API%20record%20%28web%29.md).

## Key claims

- "Our analysis reveals that QAic achieves competitive energy efficiency with advantages on specific models while enabling more granular hardware allocation" (Abstract)
- "some 70B models operate on as few as 1 QAic card versus 8 A100 GPUs required, with 20× lower power consumption (148 W vs 2,983 W)" (Abstract)
- "The platform currently supports over 1,400 GPUs utilized by more than 300 research groups and classrooms" (2.1, on the NRP)
- "The NRP has 8 Qualcomm Cloud AI 100 Ultra cards deployed in a single node at the San Diego Supercomputer Center." (2.5)
- "While A100 GPUs demonstrate higher absolute throughput on most models" (4, Results)
- "A100 GPUs excel in raw throughput for latency-sensitive applications, while QAic offers advantages in power-constrained environments, multi-tenant scenarios, and deployments requiring fine-grained resource allocation with lower minimum deployment thresholds." (5, Conclusion)

## Evidence and method

A benchmark study on dedicated NRP nodes. It tests 12 open models with the vLLM serving software, 30 test settings for each model, and reads power from vendor tools. The authors say that repeated trials vary by less than 5 percent. No reviewer has checked this version. The acknowledgements say the authors edited the paper with language models hosted on the NRP.

## Limits

- The power figures are for the configurations the authors chose. The paper says that some of the models "could potentially run on fewer A100 GPUs".
- The study uses one QAic node and A100 nodes of the NRP. It does not test other accelerators.
- Table 3 assumes perfect load balancing. In it, the QAic advantage is below 1 for 9 of 12 models.
- The paper gives no purchase price, no operating cost and no California usage figure.
