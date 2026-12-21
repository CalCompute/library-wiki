---
title: LMSYS 2023 Vicuna open-source chatbot (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, B, vicuna, open-source-models, fine-tuning, training-cost, spot-instances, gpu, llm-evaluation, uc-berkeley]
elements: [A, B]
origin: web
tier: institutional
citable: yes, attributed
url: https://lmsys.org/blog/2023-03-30-vicuna/
rehost: no
---

# LMSYS 2023 Vicuna open-source chatbot (web)

## Citation

The Vicuna Team. "Vicuna: An Open-Source Chatbot Impressing GPT-4 with 90%* ChatGPT Quality." LMSYS Org blog, March 30, 2023. https://lmsys.org/blog/2023-03-30-vicuna/. The page's citation block lists 12 authors, Wei-Lin Chiang first and Eric P Xing last (blog post, not peer reviewed). Read 2026-12-20.

## Bottom line

- The post introduces Vicuna-13B, an open-source chatbot made by fine-tuning the LLaMA model on about 70,000 user-shared conversations.
- The authors report a training cost of about $300 for the 13B model and about $140 for the 7B model. Training ran on 8 A100 GPUs in one day, with cheaper spot instances.
- With GPT-4 as the judge on 80 questions, the authors report Vicuna at about 90 percent of ChatGPT quality. They say the method is not yet rigorous.
- The team comes from UC Berkeley, Carnegie Mellon University (CMU), Stanford, UC San Diego and the Mohamed bin Zayed University of Artificial Intelligence (MBZUAI).

## Background

LMSYS Org publishes the post. The page describes the work as a joint effort of several universities. It releases code under the Apache License 2.0 and model weights for non-commercial use. It says it has no plan to release the dataset. The authors have a stake: the post presents their own model and tools.

## Key claims

- "We introduce Vicuna-13B, an open-source chatbot trained by fine-tuning LLaMA on user-shared conversations collected from ShareGPT." (opening paragraph)
- "The cost of training Vicuna-13B is around $300." (opening paragraph)
- "The training was done with PyTorch FSDP on 8 A100 GPUs in one day." (Overview)
- "It supports flexible plug-in of GPU workers from both on-premise clusters and the cloud." (Serving)
- "While this proposed evaluation framework demonstrates the potential for assessing chatbots, it is not yet a rigorous or mature approach" (How To Evaluate a Chatbot?)
- "This is a joint effort with collaborators from multiple institutions, including UC Berkeley, CMU, Stanford, UC San Diego, and MBZUAI." (The Team)

## Evidence and method

A research group's blog post with a method description and a table of training costs. The evaluation uses eight question categories with ten questions each. GPT-4 scored the answers. The authors name this a preliminary and non-scientific evaluation. The cost figures are the authors' own and are not independently checked.

## Limits

- The post gives costs for one model and one training run. It does not give the cost of the A100 GPUs or the spot price.
- It does not describe a public compute program. It does not mention CalCompute or the statute.
- The post links a later paper on GPT-4 based evaluation (arXiv 2306.05685). This entry does not cover that paper. The library has a page on the same group's later conference paper: [Chiang et al 2024 ICML Chatbot Arena (web)](Chiang%20et%20al%202024%20ICML%20Chatbot%20Arena%20%28web%29.md).
