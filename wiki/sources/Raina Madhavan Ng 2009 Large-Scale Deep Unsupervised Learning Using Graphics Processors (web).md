---
title: Raina Madhavan Ng 2009 Large-Scale Deep Unsupervised Learning Using Graphics Processors (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, gpu-computing, deep-learning, stanford, icml, machine-learning, california]
elements: [A]
origin: web
tier: peer-reviewed
citable: yes
url: https://ai.stanford.edu/~ang/papers/icml09-LargeScaleUnsupervisedDeepLearningGPU.pdf
rehost: no
---

# Raina Madhavan Ng 2009 Large-Scale Deep Unsupervised Learning Using Graphics Processors (web)

## Citation

Raina, Rajat, Anand Madhavan and Andrew Y. Ng. "Large-scale Deep Unsupervised Learning using Graphics Processors." Stanford University Computer Science Department, Stanford, CA. Proceedings of the 26th International Conference on Machine Learning (ICML), Montreal, Canada, 2009. The copy read is the authors' PDF on a Stanford server. https://ai.stanford.edu/~ang/papers/icml09-LargeScaleUnsupervisedDeepLearningGPU.pdf. Not rehosted: the download stays in `.cache/`; read 2026-12-20.

## Bottom line

- The paper shows that graphics processing units (GPUs) train two model types much faster than a dual-core central processing unit (CPU). The types are deep belief networks (DBNs) and sparse coding.
- It reports that the time to learn a four-layer DBN with 100 million free parameters falls from several weeks to about one day.
- It reports a 5 to 15 times speedup for sparse coding over previous methods.
- The authors say that slow training forces researchers to use smaller models or fewer training examples.

## Background

The authors are at the Computer Science Department of Stanford University. The work appeared at the International Conference on Machine Learning (ICML) in 2009. The paper credits support from the Defense Advanced Research Projects Agency (DARPA) and the Office of Naval Research. It uses NVIDIA GPUs and the CUDA programming model, and it gives its hardware set-up in a figure.

## Key claims

- "70 times faster than a dual-core CPU" (Abstract)
- "four-layer DBN with 100 million free" (Abstract)
- "5 to 15-fold speedup over previous methods." (Abstract)
- "to use fewer training examples" (Abstract)
- "order of magnitude difference between our desired model" (Table 1 caption)
- "Graphics processors are able to exploit finer-grained" (7. Discussion)
- "This work was supported by the DARPA" (Acknowledgments)

## Evidence and method

A conference paper that passed review for ICML 2009. It gives its method and compares running times with a multicore CPU baseline in three tables. The reported speedups are the authors' own measurements on the GPU that its Figure 1 shows. The Markdown copy of the PDF runs the two page columns together, so the quotations above are short fragments that sit inside one line. Read the PDF for full sentences.

## Limits

- The paper does not give the price of the hardware or the cost of the training runs.
- Its speedups are for two model types and for hardware sold in 2009.
- It does not mention public computing, CalCompute or the statute.
- It gives no figure on access to GPUs for researchers outside the authors' group.
