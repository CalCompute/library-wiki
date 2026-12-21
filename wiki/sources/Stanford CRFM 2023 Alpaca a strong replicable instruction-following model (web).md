---
title: Stanford CRFM 2023 Alpaca a strong replicable instruction-following model (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, B, D, alpaca, llama, fine-tuning, open-models, academic-compute, cost, release-decision, stanford]
elements: [A, B, D]
origin: web
tier: institutional
citable: yes, attributed
url: https://crfm.stanford.edu/2023/03/13/alpaca.html
rehost: no
---

# Stanford CRFM 2023 Alpaca a strong replicable instruction-following model (web)

## Citation

Taori, Rohan; Gulrajani, Ishaan; Zhang, Tianyi; Dubois, Yann; Li, Xuechen; Guestrin, Carlos; Liang, Percy; Hashimoto, Tatsunori B. "Alpaca: A Strong, Replicable Instruction-Following Model." Stanford Center for Research on Foundation Models (CRFM) blog, March 13, 2023. https://crfm.stanford.edu/2023/03/13/alpaca.html. Read 2026-12-20.

The page is a research group's blog post. It is not a peer-reviewed paper.

## Bottom line

- The post introduces Alpaca 7B, a language model fine-tuned from Meta's LLaMA 7B model on 52,000 instruction-following demonstrations.
- The authors report less than $500 for the data, using the OpenAI API. They report less than $100 for the first fine-tuning run, 3 hours on 8 A100 graphics processing units (GPUs).
- In a blind comparison on one evaluation set, Alpaca won 90 comparisons against OpenAI's text-davinci-003, which won 89.
- The authors limit use to academic research. They cite the LLaMA license, OpenAI's terms of use and missing safety measures. A later update says the authors disabled the public demo.

## Background

The Center for Research on Foundation Models (CRFM) at Stanford published the post with support from the Stanford Institute for Human-Centered AI. Five student authors did the human evaluation. The post explains the training recipe, a preliminary evaluation, known limits, the assets released and the reasons for the release.

## Key claims

- "there is no easily accessible model that comes close in capabilities to closed-source models such as OpenAI’s text-davinci-003" (Overview)
- "Alpaca is a language model fine-tuned using supervised learning from a LLaMA 7B model on 52K instruction-following demonstrations generated from OpenAI’s text-davinci-003." (Training recipe)
- "Our data generation process results in 52K unique instructions and the corresponding outputs, which costed less than $500 using the OpenAI API." (Training recipe)
- "fine-tuning a 7B LLaMA model took 3 hours on 8 80GB A100s, which costs less than $100 on most cloud compute providers" (Training recipe)
- "Alpaca wins 90 versus 89 comparisons against text-davinci-003." (Preliminary evaluation)
- "we have not designed adequate safety measures, so Alpaca is not ready to be deployed for general use" (Overview)
- "We acknowledge that our evaluation may be limited in scale and diversity." (Preliminary evaluation)

## Evidence and method

The document is a research group's account of its own work. The authors compare the two models in a blind pairwise test. The five student authors judge the outputs, on inputs from the self-instruct evaluation set. The post states its cost figures without a breakdown. The authors released the code and data on GitHub and describe the model's own limits, such as hallucination.

## Limits

- The evaluation is small and the post says so. It is not a benchmark study.
- The cost figures cover one run on one model size. They do not include staff time, earlier experiments or the cost to pretrain LLaMA.
- The post states that the model weights are not yet released and that the demo is now disabled.
- It does not mention public computing, CalCompute or the statute.
