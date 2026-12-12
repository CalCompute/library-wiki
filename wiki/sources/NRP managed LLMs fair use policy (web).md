---
title: NRP managed LLMs fair use policy (web)
type: source
created: 2026-12-07
updated: 2026-12-07
source_count: 1
tags: [A, D, nrp, nautilus, llm-inference, fair-use, usage-policy, sdsc]
elements: [A, D]
origin: web
tier: institutional
citable: yes
url: https://nrp.ai/documentation/userdocs/ai/llm-managed/fair-use/
rehost: no
---

# NRP managed LLMs fair use policy (web)

## Citation

National Research Platform (NRP). "Fair Use Policy." NRP documentation, Managed LLMs. Last updated Nov. 13, 2026. https://nrp.ai/documentation/userdocs/ai/llm-managed/fair-use/. Cached copy: `.cache/web/2026-12-07 NRP managed LLMs fair use policy.md`. Fetched 2026-12-07. Read 2026-12-07.

## Bottom line

- The NRP runs large language models (LLMs) as a managed service. This page sets the fair use limits for each model.
- A gateway limits each API token to 48,000 output tokens per minute for each model. Each user can send 2, 8 or 16 requests at the same time, by model.
- Users from the San Diego Supercomputer Center (SDSC) and Internet2 get twice the limits, because those two gave GPU nodes for the service. All use is non-profit and non-commercial.

## Background

The NRP documentation has a section on its managed LLMs. This page sets the limits that keep the service stable for all users. It names the models in three groups by the number of requests a user can send at once. It tells script writers how to retry when a model is down.

## Key claims

- "The LLM gateway enforces one limit automatically: 48,000 output tokens per minute per API token and model, beyond which requests receive HTTP 429." (opening)
- Requests that use 35% or more of a model's context length are limited to one at a time. Shorter requests together "should not exceed 35% of the model’s context length in total". (Caution)
- The table gives the maximum number of requests at once for each user. It is "2" for "kimi", "glm-5"; "8" for "minimax", "qwen3-small", "gemma", "gemma-small"; and "16" for "qwen3", "deepseek-v4-flash", "service", "gpt-oss", "qwen3-embedding". (table)
- "San Diego Supercomputer Center (SDSC) and Internet2 have contributed their GPU nodes for managed LLM inference. Therefore, users affiliated with these organizations are granted twice the limits and separately arrangeable higher-volume sessions." (after the table)
- "Models may go down and come back up at various times for maintenance." (Note)
- "The National Research Platform is non-profit and non-commercial. All usage of the cluster, including LLMs, is non-profit and non-commercial, as per the" Acceptable Use Policy (AUP). (closing)

## Evidence and method

A page of user documentation that states operating limits. It gives the limits and the model names. It gives no data on use, wait times or capacity.

## Limits

- The page does not say how many GPUs serve the LLMs, or which GPUs.
- It does not say who can get an API token. The NRP's general policies cover access ([NRP Policies (web)](NRP%20Policies%20%28web%29.md)).
- It gives short model names only, without versions or sizes.
- The limits are "current" and can change. The page was last updated on Nov. 13, 2026.
- The source is not rehosted. Its address is above.
