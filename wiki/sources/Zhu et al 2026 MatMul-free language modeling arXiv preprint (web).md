---
title: Zhu et al 2026 MatMul-free language modeling arXiv preprint (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, efficiency, neuromorphic, language-models, uc-santa-cruz, intel, preprint]
elements: [A]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2406.02528
rehost: no
---

# Zhu et al 2026 MatMul-free language modeling arXiv preprint (web)

## Citation

Rui-Jie Zhu, Yu Zhang, Steven Abreu, Ethan Sifferman, Tyler Sheaves, Yiqiao Wang, Dustin Richmond, Sumit Bam Shrestha, Peng Zhou and Jason K. Eshraghian. "Scalable MatMul-free Language Modeling." arXiv:2406.02528v7 [cs.CL], July 25, 2025. 26 pages. Marked "Preprint." https://arxiv.org/pdf/2406.02528. Fetched 2026-12-19. Read 2026-12-20. Cached copy: `.cache/web/2026-12-19 Zhu et al 2026 MatMul-free language modeling arXiv preprint.md` (original: `.cache/web/2026-12-19 Zhu et al 2026 MatMul-free language modeling arXiv preprint.pdf`). The Markdown copy lost the spaces between words; the quotations below were checked against `pdftotext` output of the original.

## Bottom line

- This is version 7 of an arXiv preprint. It says that a language model can run with no matrix multiplication (MatMul) and keep strong performance, in tests up to 2.7B parameters.
- It reports savings on a graphics processing unit (GPU): up to 61% less memory in training and over 10 times less in inference.
- It reports that the model on Intel's Loihi 2 neuromorphic chip gives 4 times the throughput and 10 times less energy than edge GPUs.
- The peer-reviewed version is a different document: [Zhu et al 2026 Nature Computational Science MatMul-free record (web)](Zhu%20et%20al%202026%20Nature%20Computational%20Science%20MatMul-free%20record%20%28web%29.md).

## Background

Authors from UC Santa Cruz, Soochow University, the University of Groningen, LuxiTech and Intel Labs wrote the paper. A footnote says that one author's work was done during an internship at Intel Labs. The paper names Intel's Loihi 2 platform and the Hala Point system of 1,152 Loihi 2 chips. Its code is at https://github.com/ridgerchu/matmulfreellm.

## Key claims

- "We demonstrate that MatMul operations can be eliminated from LLMs while maintaining strong performance, even at billion-parameter scales." (Abstract)
- "a GPU-efficient implementation reduces memory consumption by up to 61% during training and over 10× during inference." (Abstract)
- "the model leverages asynchronous processing to achieve 4× higher throughput with 10× less energy than edge GPUs." (Abstract)
- "As the model size increases, the performance gap between MatMul-free LM and Transformer++ narrows, which is consistent with the scaling law." (Section 4, Performance on Downstream Tasks)
- "It is worth noting that for model sizes larger than 2.7B, the results are simulated using randomly initialized weights." (Section 5.2, Inference Efficiency Optimization on GPU)
- "For the largest model size of 13B parameters, the MatMul-free LM uses only 4.19 GB of GPU memory and has a latency of 695.48 ms, whereas Transformer++ requires 48.50 GB of memory and exhibits a latency of 3183.10 ms." (Section 5.2)
- "our model maintains consistent 59.4 tokens/second throughput at a highly efficient 70.8 mJ/token" (Section 1, Main)

## Evidence and method

The authors train MatMul-free models of 370M, 1.3B and 2.7B parameters, and compare them with Transformer++ baselines on zero-shot language tasks and on a scaling-law fit. They measure GPU memory and latency on an NVIDIA A100 80GB GPU. They run the 370M model on Loihi 2 and compare it with Transformer baselines on an NVIDIA Jetson Orin Nano.

## Limits

- This is a preprint. The library does not hold the peer-reviewed version in full text.
- The models trained are 2.7B parameters or smaller. The paper simulates larger sizes with random weights.
- The hardware results come from one neuromorphic platform and one edge GPU. The paper does not cover cost, access or governance.
- > ⚠️ Contradiction: this preprint gives "over 10×" less memory in inference, 4 times the throughput and 10 times less energy than edge GPUs. The journal abstract gives 11.5 times at 14B parameters, 5 times and 28 times. See [Zhu et al 2026 Nature Computational Science MatMul-free record (web)](Zhu%20et%20al%202026%20Nature%20Computational%20Science%20MatMul-free%20record%20%28web%29.md). The two documents are different versions of one study.
