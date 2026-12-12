---
title: RAND Securing AI Model Weights (web)
type: source
created: 2026-12-05
updated: 2026-12-05
source_count: 1
tags: [C, rand, model-weights, cybersecurity, frontier-models, security-levels]
elements: [C]
origin: web
tier: institutional
citable: yes
url: https://www.rand.org/content/dam/rand/pubs/research_reports/RRA2800/RRA2849-1/RAND_RRA2849-1.pdf
rehost: no
---

# RAND Securing AI Model Weights (web)

## Citation

Sella Nevo, Dan Lahav, Ajay Karpur, Yogev Bar-On, Henry Alexander Bradley and Jeff Alstott. "Securing AI Model Weights: Preventing Theft and Misuse of Frontier Models." Research Report RR-A2849-1. RAND Corporation, Meselson Center, 2024 (row date May 30, 2024; revised June 2024). ISBN 978-1-9774-1337-6. PDF. https://www.rand.org/content/dam/rand/pubs/research_reports/RRA2800/RRA2849-1/RAND_RRA2849-1.pdf. Fetched 2026-12-05. Read 2026-12-05.

## Bottom line

- The report studies how to protect the weights of frontier artificial intelligence (AI) models from theft. It identifies about 38 attack vectors and five classes of attackers.
- It defines five security levels, SL1 to SL5. Each level can likely stop attacks by a more capable class of attacker, from amateurs to the top nation-states.
- It lists urgent steps for frontier AI organizations, such as fewer people with access to weights and insider threat programs.

## Background

RAND's Meselson Center did the work, with gifts from RAND supporters. It is the final report after an interim report of 2023. RAND later wrote a standard for one of the levels, SL3 ([RAND Achieving AI Model Weight Security Level 3 (web)](RAND%20Achieving%20AI%20Model%20Weight%20Security%20Level%203%20%28web%29.md)). The EU General-Purpose AI Code of Practice names this report as security guidance ([EU GPAI Code of Practice Safety and Security chapter (web)](EU%20GPAI%20Code%20of%20Practice%20Safety%20and%20Security%20chapter%20%28web%29.md), Measure 7.3).

## Key claims

- "We identify approximately 38 meaningfully distinct attack vectors." (Summary, Figure S.1, p. v)
- "About a dozen attack vectors are likely infeasible for nonstate actors, but they are feasible for state actors, highlighting the need for significantly more-capable security systems to defend against state actors." (Summary, Figure S.1, p. v)
- "The security levels are not meant to be used as a standard." (Summary, Figure S.1)
- "Centralize all copies of weights to a limited number of access-controlled and monitored systems." (Recommendations, p. vi)
- "In particular, protecting models that are interacting with the internet against the most capable threat actors is currently not feasible." (Recommendations, p. vi)
- "SL3 A system that can likely thwart cybercrime syndicates or insider threats (OC3)." (Figure 6.1, p. 21)

## Evidence and method

A research report. The authors listed attack vectors "based primarily on the literature and suggestions from our interviewed experts", with "hundreds of real-world examples" of successful attacks. They estimated which attacker classes can carry out each vector, and defined benchmark security systems for each level. Not all consulted experts support all its conclusions, as the report states.

## Limits

- The analysis "focuses on foundation models, and specifically large language models and similar multimodal models" (Summary, p. v).
- The library read the front matter, the Summary, the Recommendations and the definition of the levels, not every chapter.
- RAND does not allow posting of the PDF online, so it is not rehosted.
- The report says nothing about California, SB 53 or CalCompute.
