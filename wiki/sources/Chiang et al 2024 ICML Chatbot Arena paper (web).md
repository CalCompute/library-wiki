---
title: Chiang et al 2024 ICML Chatbot Arena paper (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [D, evaluation, benchmarks, llm, human-preference, peer-reviewed, icml]
elements: [D]
origin: web
tier: peer-reviewed
citable: yes
url: https://raw.githubusercontent.com/mlresearch/v235/main/assets/chiang24b/chiang24b.pdf
rehost: no
---

# Chiang et al 2024 ICML Chatbot Arena paper (web)

## Citation

Wei-Lin Chiang, Lianmin Zheng, Ying Sheng, Anastasios N. Angelopoulos, Tianle Li, Dacheng Li, Banghua Zhu, Hao Zhang, Michael I. Jordan, Joseph E. Gonzalez and Ion Stoica (UC Berkeley, Stanford and UC San Diego). "Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference." Proceedings of the 41st International Conference on Machine Learning (ICML), Vienna, Austria. Proceedings of Machine Learning Research (PMLR) 235, 2024. The copy shows no month and no DOI. https://raw.githubusercontent.com/mlresearch/v235/main/assets/chiang24b/chiang24b.pdf. Read 2026-12-19.

## Bottom line

- The paper describes Chatbot Arena, a free website where users compare answers from two anonymous large language models (LLMs) and vote for the better one.
- By January 2024 the platform had about 240,000 votes from about 90,000 users, covering more than 50 models and more than 100 languages.
- The authors use the Bradley-Terry model to turn pairwise votes into model rankings. They add a sampling rule that chooses which model pairs to show.
- They report topic modeling of the prompts and a check of the votes against expert labels.
- The paper names two limits: the user base and the focus on helpfulness over safety.

## Background

The authors work at UC Berkeley, Stanford and UC San Diego. The platform has run since April 2023. The paper says that leading LLM developers cite the leaderboard. It also says that the authors will release a dataset of more than 100,000 pairwise votes.

## Key claims

The Markdown copy of this paper lost the spaces between many words in its two-column layout. The quotations below keep the spacing of the copy.

- "wehavereceivedaround240Kvotesfromover90Kusers." (Section 3.2, Data Statistics)
- "We began collecting data in April 2023." (Section 3.2, Data Statistics)
- "Inthispaper, weintroduceChatbotArena, thefirstopen," (Section 2, Related Work)
- "Toavoidmisuse,weadoptOpenAImoderationAPItoflag" (Section 3.1, Interface)
- "Thepipelineidentifies600clusterscoveringawiderangeof" (Section 6.1, Topic Modeling on User Prompts)
- "thehelpfulnessofLLMsbutoverlookstheirsafetyaspects." (Section 8, Discussion, Limitations)
- "ThisprojectispartlysupportedbysponsorshipfromKaggle," (Acknowledgments)

## Evidence and method

This is a peer-reviewed conference paper. The data come from live use of the platform. Each user asks one prompt, reads two anonymous answers, and votes for one or for a tie. Table 1 compares the platform with two other human preference datasets (Anthropic HH and OpenAssistant). The Table 1 row for Chatbot Arena, as of 2024-01-21, lists 243,329 conversations, 50 models, 90,051 users and 149 languages.

Section 6 studies prompt diversity with a topic pipeline and tests whether prompts separate models. Section 7 tests the ranking method on 213,576 historical votes. It reports that an adaptive sampling rule needs less data than random sampling for the same precision. It also reports a method to detect anomalous users.

The Acknowledgments list sponsors that include Kaggle, MBZUAI, a16z, Together AI, Anyscale, Hugging Face and several technology companies.

## Limits

- The paper covers the evaluation of language models by human preference. It does not cover compute, funding or public programs.
- The authors expect the users to be mostly LLM hobbyists and researchers. They state that the prompts come mainly from an online chat interface.
- The paper measures helpfulness. It says a parallel mechanism for safety is necessary.
- The version is the ICML 2024 proceedings copy. The platform and its rankings changed after January 2024.
- The Markdown copy has lost spaces and some table layout. The PDF is the authority for exact wording.
