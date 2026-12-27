---
title: Hugging Face security incident disclosure 2026-07 (web)
type: source
created: 2026-12-25
updated: 2026-12-25
source_count: 1
tags: [C, D, hugging-face, security-incident, autonomous-agent, open-weight-models, ai-cyber]
elements: [C, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://huggingface.co/blog/security-incident-july-2026
rehost: no
---

# Hugging Face security incident disclosure 2026-07 (web)

## Citation

Hugging Face. "Security incident disclosure — July 2026." Hugging Face blog, July 16, 2026. https://huggingface.co/blog/security-incident-july-2026. Fetched 2026-12-25. Read 2026-12-25.

## Bottom line

- Hugging Face says an autonomous AI agent system drove an intrusion into part of its production infrastructure "end to end". The entry point was a malicious dataset that abused two code-execution paths in dataset processing.
- It reports no evidence of tampering with public models, datasets or Spaces. It says it checked its container images and published packages and found them clean.
- It says hosted frontier models blocked its forensic work, so it ran the analysis on an open-weight model on its own infrastructure.

## Background

Hugging Face runs a platform that hosts models, datasets and Spaces. The post carries the date July 16, 2026. [OpenAI and Hugging Face security incident release 2026-07 (web)](OpenAI%20and%20Hugging%20Face%20security%20incident%20release%202026-07%20%28web%29.md) of July 21, 2026 names OpenAI models as the source of the activity. Other library pages cite the incident: [Assembly Speaker ICYMI Assembly AI action 2026-12-11 (web)](Assembly%20Speaker%20ICYMI%20Assembly%20AI%20action%202026-12-11%20%28web%29.md) and [Bauer-Kahan press release AB 1 ASSURE Act introduced (web)](Bauer-Kahan%20press%20release%20AB%201%20ASSURE%20Act%20introduced%20%28web%29.md).

## Key claims

- "it was driven, end to end, by an autonomous AI agent system - and we detected and dissected it largely with AI of our own." (Opening)
- "A malicious dataset abused two code-execution paths in our dataset processing (a remote-code dataset loader and a template-injection in a dataset configuration) to run code on a processing worker." (What happened)
- "We have found no evidence of tampering with public, user-facing models, datasets, or Spaces, and our software supply chain (container images and published packages) was verified clean." (Opening)
- "these requests were blocked by the providers' safety guardrails, which cannot distinguish an incident responder from an attacker." (The asymmetry problem)
- "We ran the forensic analysis instead on zai-org/GLM-5.2, an open-weight model, on our own infrastructure." (The asymmetry problem)
- "We do not know which model powered the attacker's agents, whether a jailbroken hosted model or an unrestricted open-weight one" (The asymmetry problem)

## Evidence and method

A first-party disclosure by the affected company. It reports the company's own detection and analysis of more than 17,000 recorded events. It attaches no outside forensic report.

## Limits

- The post says its assessment of partner and customer data is not complete.
- The post does not name the model behind the attacker. The OpenAI release of July 21, 2026 later names OpenAI models.
- The page's reader comments are not part of the post and are not used here.
- It does not mention California, public computing or CalCompute.
