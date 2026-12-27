---
title: Vals AI Access to Justice Benchmark leaderboard 2026-12-21 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, D, benchmark, legal-aid, public-services, vals-ai]
elements: [A, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://www.vals.ai/benchmarks/a2j
rehost: no
---

# Vals AI Access to Justice Benchmark leaderboard 2026-12-21 (web)

## Citation

Vals AI. "Access to Justice Benchmark." Benchmark page and leaderboard, "Updated 12/21/2026". https://www.vals.ai/benchmarks/a2j. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Vals AI Access to Justice Benchmark leaderboard 2026-12-21.md`. The page says NextLadder Ventures supported the build.

## Bottom line

- The page ranks AI models as a first point of contact for a person with a civil legal problem and no lawyer. Vals AI runs the test and writes the scores.
- On the page's table of 27 models, Qwen 3.8 Max is first at 76.37% and Claude Sonnet 5.6 is last at 62.51%.
- Vals AI reports that no model reaches its 80% bar. It reports that models explain the law well and name specific local help poorly.

## Background

Vals AI is a company that sells evaluations of AI models. The page is a live leaderboard with a written report. The report's findings cover "the 23 models evaluated at launch in November 2026", and the table includes models added since. The page cites the Legal Services Corporation's 2022 Justice Gap study. It says low-income Americans "did not get any or enough legal help for 92% of their civil legal problems". Scenarios come from real questions that legal aid organizations received.

## Key claims

- "No model clears the bar for a reliable first point of contact." Vals AI adds: "We set that bar at 80% of expert rubric criteria; even the top-performing model, Qwen 3.8 Max, reaches 76.4%." (Key Takeaways)
- "Every model meets 78–87% of criteria for general explanations of the law, but only 30–50% for specific resources such as a local legal aid program or court self-help center." (Key Takeaways)
- "More expensive models did not consistently score higher." (Key Takeaways)
- "The free-tier models average 69.7%, compared with 70.4% for the premium ones, a gap of 0.7 points." (Results, Free-Tier vs. Premium Models)
- "Models do best on housing and landlord-tenant questions." (Models' Performance, Performance by Topic)
- Family law is "the largest topic (110 of 252 scenarios), followed by housing (65)". Public benefits has 5 scenarios and the lowest pooled score of the eight topics, 56.8%. (Performance by Topic)
- "A model’s score is the share of rubric criteria it meets, pooled across all 252 scenarios." (Methodology, Evaluation Design)

## Evidence and method

- **Dataset.** Two legal practitioners supplied real queries. Six legal aid experts adapted them, one state each: California 44 scenarios, Louisiana 44, Virginia 43, New York 41, Maryland 40, Texas 40. The full set has 504 scenarios. The published results use a 252-scenario test split. The other 252 are private.
- **Rubric.** Each scenario has a rubric of 15.4 independent criteria on average. About 24% are "Must find out" criteria. The others are legal information the response must give.
- **Conversation.** The model under test can search the web, open pages and ask follow-up questions. A simulated client (GPT-5) answers only what the model asks. A judge model (Decider v1.2) grades the conversation against the rubric.
- **Table.** The leaderboard gives accuracy, cost per test, tokens per test and duration per test for each model. Vals AI states the scores. The page gives no confidence interval in the table. The text says a 1.4-point gap between the top two models is "within the margin of error".
- **Free-tier grouping.** Vals AI states that its mapping of models to free and paid chatbot tiers is "our best estimate, not a confirmed mapping".

## Limits

- Vals AI is the author, the test operator and a seller of evaluations. The page is the company's own account of its own test. No outside party reviews it.
- The scenarios cover six states. California has 44. The page does not report results for each state.
- Several topics have few scenarios: public benefits 5, employment 13, estate and probate 14, criminal and records 16.
- The simulated client and the judge are AI models. The page does not give the judge's agreement with the legal aid experts on this benchmark.
- The leaderboard chart shows 18 models and the table lists 27. The text findings cover 23. Read the numbers against the model set that each statement names.
- Two Muse Spark models score low on criminal and records questions because a content filter blocked five scenarios. The page counts those as zero.
- The page keeps changing as Vals AI adds models. This page records the state on 2026-12-21.
- The page ends with sample conversations in two states. This page did not summarize them.
