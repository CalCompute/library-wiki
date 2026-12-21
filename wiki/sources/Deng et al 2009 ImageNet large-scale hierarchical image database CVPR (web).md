---
title: Deng et al 2009 ImageNet large-scale hierarchical image database CVPR (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, imagenet, dataset, computer-vision, training-data, crowdsourcing, wordnet]
elements: [A]
origin: web
tier: peer-reviewed
citable: yes
url: https://web.archive.org/web/20261019112940id_/https://image-net.org/static_files/papers/imagenet_cvpr09.pdf
rehost: no
---

# Deng et al 2009 ImageNet large-scale hierarchical image database CVPR (web)

## Citation

Jia Deng, Wei Dong, Richard Socher, Li-Jia Li, Kai Li and Li Fei-Fei. "ImageNet: A Large-Scale Hierarchical Image Database." Department of Computer Science, Princeton University. Conference paper for CVPR (Conference on Computer Vision and Pattern Recognition), 2009. The copy prints no venue line and no date. The file name (`imagenet_cvpr09.pdf`) and the row for this source give the venue and June 2009.

Copy read: the Internet Archive capture of 2026-10-19 of the PDF at image-net.org, https://web.archive.org/web/20261019112940id_/https://image-net.org/static_files/papers/imagenet_cvpr09.pdf. Read 2026-12-20.

## Bottom line

- The paper introduces ImageNet, a database of images organized by the noun hierarchy of WordNet. WordNet groups words into "synsets", each one a concept.
- The current version has 12 subtrees, 5247 synsets and 3.2 million images. The authors aim for about 50 million images.
- Workers on Amazon Mechanical Turk (AMT) verified the candidate images. The authors report 99.7% average precision on a sample of 80 synsets.
- Three tests use the data: object recognition, tree-based classification and object localization.

## Background

The authors are at the Department of Computer Science of Princeton University. They collect candidate images from internet search engines and ask paid AMT workers to verify them. The acknowledgment lists a National Science Foundation grant, research grants from Google, Intel, Microsoft and Yahoo!, and personal fellowships. The authors made the database and gain from its use.

## Key claims

- "Over 50% synsets have more than 500 images." (Section 2, Figure 2 caption)
- "About 20% of the synsets have very few images." (Section 2, Figure 2 caption)
- "verified the correctness of each of the images" (Section 2, Figure 4 caption)
- "Performance can be significantly improved by enlarging the dataset." (Section 4.1, object recognition)
- "We form a common negative image set by aggregating 10 images randomly sampled from each synset." (Section 4.2, tree-based classification)
- "At nearly all levels, the performance of the tree-max classifier is consistently higher than the independent classifier." (Section 4.2, tree-based classification)

## Evidence and method

This is a conference paper. It says that anonymous reviewers commented on it. It describes how the authors collect and clean the data, compares ImageNet with other datasets, and reports three experiments. The paper gives counts, precision values and receiver operating characteristic curves.

## Limits

- The paper does not mention California, public computing, CalCompute or the statute. Its authors are at Princeton University.
- The numbers describe ImageNet in 2009, not a later version.
- The paper gives no labeling cost and no compute cost.
- The Markdown copy of the PDF has two-column text with missing spaces and merged table cells. The quotations come from the clean passages. The figures are not read.
