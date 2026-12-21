---
title: Beaglehole et al 2025 Toward universal steering and monitoring of AI models arXiv preprint (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, B, ai-safety, interpretability, model-steering, arxiv, expanse, access, ucsd]
elements: [A, B]
origin: web
tier: preprint
citable: yes, attributed
url: https://arxiv.org/pdf/2502.03708
rehost: no
---

# Beaglehole et al 2025 Toward universal steering and monitoring of AI models arXiv preprint (web)

## Citation

Daniel Beaglehole, Adityanarayanan Radhakrishnan, Enric Boix-Adserà and Mikhail Belkin. "Toward universal steering and monitoring of AI models." arXiv:2502.03708v2 [cs.CL], 28 May 2025 (preprint, not peer reviewed; version 2). https://arxiv.org/pdf/2502.03708. A peer-reviewed version appeared in Science: see [Beaglehole et al 2026 Science steering and monitoring Crossref record (web)](Beaglehole%20et%20al%202026%20Science%20steering%20and%20monitoring%20Crossref%20record%20%28web%29.md). The preprint gives no DOI. Copy: `.cache/web/2026-12-20 Beaglehole et al Toward universal steering and monitoring of AI models arXiv.md` (not rehosted). Fetched 2026-12-20. Read 2026-12-20.

## Bottom line

- The preprint describes a method to extract linear representations of concepts in large AI models. The authors use the representations to steer the models and to monitor misaligned content.
- The authors give one compute figure. On one NVIDIA A100 GPU, steering toward a concept took "under one minute and fewer than 500 training samples".
- The acknowledgements say the work used SDSC Expanse GPU nodes and the NCSA Delta system, through ACCESS allocations.

## Background

The authors come from UC San Diego, the Broad Institute of MIT and Harvard, Harvard, and MIT. The preprint tests the method on language models, vision-language models and reasoning models of 8 billion to 90 billion parameters. It uses the Recursive Feature Machine algorithm. The same work appeared in Science in 2026: [Beaglehole et al 2026 Science steering and monitoring Crossref record (web)](Beaglehole%20et%20al%202026%20Science%20steering%20and%20monitoring%20Crossref%20record%20%28web%29.md).

## Key claims

- "we develop an effective, scalable approach for extracting linear representations of general concepts in large-scale AI models (language models, vision-language models, and reasoning models)." (Abstract)
- "newer, larger models are more steerable and steering can improve model capabilities beyond standard prompting." (Abstract)
- "predictive models built using concept representations are more accurate for monitoring misaligned content than using models that judge outputs directly." (Abstract)
- "using a single NVIDIA Ampere series (A100) GPU, it took under one minute and fewer than 500 training samples to identify features and steer toward a concept of interest." (Introduction)
- "Specifically, we used the resources from SDSC Expanse GPU compute nodes, and NCSA Delta system, via allocations TG-CIS220009." (Acknowledgements)

## Evidence and method

A preprint with experiments on open models. It reports quantitative results across hundreds of concepts. No reviewer has checked this version. The peer-reviewed article is the Science record named in the Citation.

## Limits

- This version is a preprint, not peer reviewed. The Science article may differ from it.
- The compute figure is for one steering run with one A100 GPU. The preprint gives no figure for the full experiments.
- The acknowledgements name the computing programs. They give no hours and no cost.
- The preprint does not mention California policy or CalCompute.
