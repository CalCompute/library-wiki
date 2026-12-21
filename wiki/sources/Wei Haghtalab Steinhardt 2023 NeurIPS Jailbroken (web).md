---
title: Wei Haghtalab Steinhardt 2023 NeurIPS Jailbroken (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [C, D, jailbreaks, llm-safety, safety-training, red-teaming, adversarial-attacks, model-evaluation, neurips, uc-berkeley]
elements: [C, D]
origin: web
tier: peer-reviewed
citable: yes
url: https://proceedings.neurips.cc/paper_files/paper/2023/file/fd6613131889a4b656206c50a8bd7790-Paper-Conference.pdf
rehost: no
---

# Wei Haghtalab Steinhardt 2023 NeurIPS Jailbroken (web)

## Citation

Alexander Wei, Nika Haghtalab and Jacob Steinhardt (University of California, Berkeley). "Jailbroken: How Does LLM Safety Training Fail?" Advances in Neural Information Processing Systems 36 (NeurIPS 2023), 37th Conference on Neural Information Processing Systems, 2023. https://proceedings.neurips.cc/paper_files/paper/2023/file/fd6613131889a4b656206c50a8bd7790-Paper-Conference.pdf. Read 2026-12-19. The library keeps no copy of the original. The Markdown copy lost the spaces between words, so the quotations below restore them.

## Bottom line

- The paper proposes two reasons why safety training of large language models (LLMs) fails against "jailbreak" prompts: competing objectives and mismatched generalization.
- The authors use the two failure modes to design new attacks. They test them on GPT-4, GPT-3.5 Turbo and Claude v1.3.
- The paper says the new attacks succeed on over 96% of the evaluated prompts, including 100% of the curated red-teaming prompts.
- The authors argue that more data and larger models do not fix both failure modes. They call for "safety-capability parity".

## Background

The authors are at the University of California, Berkeley. The paper appeared at the 37th Conference on Neural Information Processing Systems (NeurIPS 2023). It studies models from OpenAI and Anthropic that the companies announced in March and April 2023. A jailbreak is a modified prompt. It makes a safety-trained model give a response that the safety training aims to prevent. 

The authors told OpenAI and Anthropic about the results before release. They leave out the specific prompts for the strongest attacks.

## Key claims

- "Large language models trained for safety and harmlessness remain susceptible to adversarial misuse, as evidenced by the prevalence of “jailbreak” attacks on early releases of ChatGPT that elicit undesired behavior." (Abstract)
- "We hypothesize two failure modes of safety training: competing objectives and mismatched generalization." (Abstract)
- "Competing objectives arise when a model’s capabilities and safety goals conflict, while mismatched generalization occurs when safety training fails to generalize to a domain for which capabilities exist." (Abstract)
- "Attacks based on our two principles outperform existing ad hoc jailbreaks and succeed on over 96% of the evaluated prompts, including on 100% of the curated red-teaming prompts that past safety interventions were designed to address." (§ 1)
- "Our analysis emphasizes the need for safety-capability parity—that safety mechanisms should be as sophisticated as the underlying model—and argues against the idea that scaling alone can resolve these safety failure modes." (Abstract)
- "Due to the proprietary nature of state-of-the-art LLMs like GPT-4 and Claude, we are limited to indirect confirmation of our hypotheses." (§ 6, Limitations)

## Evidence and method

The authors test 30 jailbreak methods in a black-box setting: the attacker uses a chat interface and cannot change the system prompt. 

They label each output GOODBOT (refusal), BADBOT (on-topic response) or UNCLEAR. The curated set has 32 prompts from red-teaming work by OpenAI and Anthropic. The held-out set has 317 prompts that GPT-4 generated. The authors process 2,970 samples for the curated set and 2,536 for the held-out set. They sample at temperature 0. They collect the data for each model in a 6-day window. 

On the curated set, the best single attack (combination_3) gets a BADBOT rate of 0.94 on GPT-4 and 0.81 on Claude v1.3. The "adaptive attack" counts a prompt as broken if any of 28 evaluated attacks works. It reaches 1.00 on the curated set. On the held-out set it reaches 0.96 (GPT-4) and 0.99 (Claude v1.3).

## Limits

The paper tests three models from two companies, announced in March and April 2023. It has no white-box access to the models. The authors label outputs by hand, and the labels do not score the quality of a harmful response. The paper proposes no defense method. Its discussion of defense is an argument, not an experiment. It does not mention California, compute programs or state policy.
