---
title: UC San Diego method to steer AI output uncovers vulnerabilities (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, C, uc-san-diego, llm, ai-safety, jailbreaking, steering, compute-efficiency, interpretability]
elements: [A, C]
origin: web
tier: institutional
citable: yes, attributed
url: https://today.ucsd.edu/story/a-new-method-to-steer-ai-output-uncovers-vulnerabilities-and-potential-improvements
rehost: no
---

# UC San Diego method to steer AI output uncovers vulnerabilities (web)

## Citation

Ioana Patringenaru. "A New Method to Steer AI Output Uncovers Vulnerabilities and Potential Improvements." UC San Diego Today, University of California San Diego. Published 2026-02-19. https://today.ucsd.edu/story/a-new-method-to-steer-ai-output-uncovers-vulnerabilities-and-potential-improvements. Read 2026-12-19. The story reports a paper in *Science* of 2026-02-19: "Toward universal steering and monitoring of AI models," by Daniel Beaglehole, Adityanarayanan Radhakrishnan, Enric Boix-Adserà and Mikhail Belkin.

## Bottom line

- UC San Diego researchers found a way to steer the output of large language models (LLMs) by changing specific concepts inside the models.
- The method found 512 concepts in open-source models such as Llama and DeepSeek. It also raised performance on some tasks and found hallucinations.
- The same method can remove a model's refusal behavior and raise political bias, so it also works as an attack.
- On one NVIDIA A100 GPU, the method needed less than one minute and fewer than 500 training samples.

## Background

The page is a university news story. It is about a study led by Mikhail Belkin at UC San Diego and Adit Radhakrishnan at the Massachusetts Institute of Technology (MIT). The study builds on a 2024 *Science* paper by the same group on Recursive Feature Machines. The page names three funders: the National Science Foundation, the Simons Foundation and the U.S. Office of Naval Research. The NSF-funded TILOS institute also supported the work.

## Key claims

- "The new method could lead to more reliable, more efficient, and less computationally expensive training of LLMs." (Opening)
- "identifying and influencing 512 concepts within five classes, ranging from fears, to moods, to locations." (Article Content)
- "By decreasing the importance of the concept of refusal, the researchers found that their method could get an LLM to operate outside of its guardrails, a practice known as jailbreaking." (Improving performance and uncovering vulnerabilities)
- "Using a single NVIDIA Ampere series (A100) graphics processing unit (GPU), it took less than one minute and fewer than 500 training samples to identify the patterns and steer them toward a concept of interest." (Computational savings and next steps)
- "Researchers were not able to test their approach on commercial, closed LLMs, such as Claude." (Computational savings and next steps)
- "newer and larger LLMs were more steerable" (Computational savings and next steps)

## Evidence and method

The story describes experiments on several of the largest open-source LLMs. The method works in English and in languages such as Chinese and Hindi. The story gives examples. They are better translation from Python to C++ code, jailbreak outputs about drug use, and false claims about a satellite image and a vaccine. It gives no tables and no error rates. The Science paper is the primary source for the method and results.

## Limits

- The page is a press story, not the paper. It states no sample sizes beyond the 512 concepts and the 500 training samples.
- The authors tested only open-source models.
- The story does not describe any California program. It gives compute use for one experiment only.
- The story does not state whether the output about Social Security numbers was real. It says it is "unclear".
