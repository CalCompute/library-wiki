---
title: Vals AI Public Benefits Bench leaderboard 2026-12-21 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, D, benchmark, snap, public-benefits, public-services, vals-ai]
elements: [A, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://www.vals.ai/benchmarks/public-benefits-bench
rehost: no
---

# Vals AI Public Benefits Bench leaderboard 2026-12-21 (web)

## Citation

Vals AI. "Public Benefits Bench: Can AI Help People Navigate SNAP Benefits?" Benchmark page and leaderboard, version 1.1, "Updated 12/21/2026". https://www.vals.ai/benchmarks/public-benefits-bench. The page's own citation block gives the authors as Meghana Kotcherlakota, Omar Almatov and Rayan Krishnan, June 2026. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Vals AI Public Benefits Bench leaderboard 2026-12-21.md`.

## Bottom line

- The page ranks AI models on how well they answer questions about the Supplemental Nutrition Assistance Program (SNAP). Vals AI runs the test and writes the scores.
- On the page's table of 54 models, Claude Opus 5 is first at 76.93% and Laguna XS.2 is last at 41.41%.
- Vals AI writes that general-purpose AI "is not yet a reliable source of information about SNAP". It reports that follow-up questions raise scores more than web search does.

## Background

Vals AI is a company that sells evaluations of AI models. The benchmark has support from the Center for Civic Futures (CCF) and Code for America, which the page lists as partners. The page says CCF funds the study through its Public Benefit Innovation Fund. The federal government funds SNAP and the states run it. In ten states, counties run it. The page says rules and deadlines differ by state.

The written analysis reports a four-condition study first published on 2026-06-09. Models added later run in one condition only. They do not change that analysis.

## Key claims

- "Among the 12 models in this condition study, Claude Opus 4.8 leads the “both” condition at 68.1% accuracy, with MiniMax-M3 next at 64.1%, and none of them crosses 70%." (Results, Overall Model Performance)
- "Multi-turn conversation—where the AI can ask follow-up questions, just like a caseworker would—is by far the bigger lever." (Models' Use of Tools, What Helps More)
- "Across all models, switching from single-turn to multi-turn improved scores by roughly 24.5 percentage points, while adding web search alone improved scores by only about 4.5 points." (Models' Use of Tools, What Helps More)
- "The bottom line: general-purpose AI is not yet a reliable source of information about SNAP, and states are well-positioned to help address the misinformation these tools can produce." (What This Means for SNAP State Agency Leadership and Staff)
- "What holds AI back on SNAP isn’t model capability alone; it’s that the most authoritative information about how the program works at the state and local levels isn’t publicly available in formats AI systems can reliably use." (What This Means for SNAP State Agency Leadership and Staff)
- "The dataset underrepresents certain critical topics" and "California and New York account for a disproportionate share of questions". (Future Iterations)

## Evidence and method

- **Dataset.** 459 SNAP question scenarios cover all 50 states, Guam and the Virgin Islands. Each has about seven rubric criteria, 2,931 in all. SNAP policy experts validated the rubrics. The test set for published results is 230 questions. It sorts into seven lifecycle phases and 25 topics.
- **Conditions.** Four conditions test the 12 models: neither tool, web search only, multi-turn only, and both. Average pass rates are 28.2% (neither), 32.7% (web search), 52.7% (multi-turn) and 58.4% (both).
- **Roles.** The target model answers. An auditor model (GPT-5.5, "99.89% fidelity") plays the client. A judge model (Claude Opus 4.7) grades against the rubric. The page reports the judge at 80.6% accuracy against SNAP experts' ratings, on a set of graded criteria.
- **Leaderboard.** The table gives accuracy, cost per test, tokens per test and target-agent time for each model, in the "both" condition. Vals AI states the scores. The page gives no confidence interval in the table.
- **Advice.** The page also gives advice to state agencies and AI developers: publish plain-language information and an `llms.txt` file, and build narrow chatbots on agency documents. This is Vals AI's view.

## Limits

- Vals AI is the author, the test operator and a seller of evaluations. The page is the company's own account of its own test. No outside party reviews it.
- The questions are general scenarios, not recorded calls to a state office. The page says the set leans toward common pain points.
- The page names its own gaps: few questions on citizenship and immigration, and uneven state coverage. It says the July 2025 federal law changed SNAP rules. The set has many questions on work requirements and may not cover every change.
- The written analysis covers 12 models. The leaderboard table lists 54 and the chart says "Showing latest, top & frontier models (21)". The chart legend names Claude Fable 5, which is not in the 12-row condition table.
- The judge's 80.6% accuracy comes from a check against SNAP experts on a set of graded criteria. The page does not report agreement for the full dataset.
- The page keeps changing as Vals AI adds models. This page records the state on 2026-12-21.
- This page did not summarize the sample conversations, the lifecycle-phase charts or the topic charts in full.
