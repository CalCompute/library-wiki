---
title: Pydantic AI Model Registry Customer support leaderboard 2026-12-21 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, D, pydantic, benchmark, customer-support, agents, leaderboard]
elements: [A, D]
origin: web
tier: corporate
citable: yes, attributed
url: https://pydantic.dev/models/benchmarks/customer_support/
rehost: no
---

# Pydantic AI Model Registry Customer support leaderboard 2026-12-21 (web)

## Citation

Pydantic. "Pydantic AI - Customer support." Model Registry benchmark page, results updated 2026-12-21. https://pydantic.dev/models/benchmarks/customer_support/. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Pydantic AI Model Registry Customer support leaderboard 2026-12-21 (web).html`, text copy `.cache/web/2026-12-24 Pydantic AI Model Registry Customer support leaderboard 2026-12-21 (web).md`.

## Bottom line

- The page ranks 57 AI models as customer-support agents on 36 conversations from a software company's support desk. Gemini 4 Neon ranks first at 77.8%. Qwen3.7 Flash ranks last at 11.1%. The median is 50%.
- An agent reads a conversation, searches the help centre and earlier conversations, then replies, asks for more information or escalates, and cites its sources.
- Pydantic runs the tests itself and publishes the scores under CC BY 4.0. The conversations are private.

## Background

Pydantic is a software company. It makes the Pydantic AI agent library and the Pydantic AI Gateway, which gives one API key for many models. The Model Registry lists models with prices, speeds and benchmark scores.

TutorCruncher, which makes software for tutoring agencies, supplied the conversations. Pydantic anonymised them before use. It replaced names, organisations, contact details, IDs, amounts and dates with fictitious ones, and left out sensitive conversations. The 36 cases come from 91 labelled cases and run from easy to hard. The conversations date from September to November 2026. The help centre is a snapshot of 25 November 2026.

## Key claims

- "Customer support measures how well an agent handles real customer-support conversations." (page summary)
- "A case passes when the agent chose the expected action, every article and conversation it cited exists, and a panel of judge models agrees that the message covers the key points of the reply TutorCruncher's support staff actually sent, contradicts nothing in the help centre and promises nothing the product can't do." (Description)
- "Every answer is judged by the same three models, Claude Opus 5.5, GPT-6.2 Astra and Gemini 4 Carbon, and the majority decides" (Description)
- "The judges decide most passes. Their agreement with people has not yet been measured on a hand-labelled set." (Caveats)
- "36 cases, one run each, so the score moves by about 3 points per case." (Caveats)
- "Version 0.4 (20 December 2026) replaced 0.3's 10 cases, so scores from before that date are not comparable." (Caveats)

## Evidence and method

A company runs its own benchmark. The page gives "Scores from Pydantic, Our own runs" and a licence of CC BY 4.0 for the scores. Models run with tool calling only. The page has a "Code mode" column, and every row of it shows a dash.

The results table gives the best result per model. From the table:

- Scores run from 11.1% to 77.8%. The next scores after the top are 72.2% (Claude Fable 5.2 and Gemini 4 Hydrogen) and 69.4% (Muse Wonder).
- Cost per run runs from $0.0013 (DeepSeek V4.1 Flash 1017) to $0.39 (Claude Sonnet 5.5). Model time per run runs from 7.4 seconds (GPT-6 Sol) to 129.5 seconds (Gemini 4 Carbon).
- Claude Sonnet 5.5 scores 19.4% at the highest cost per run. Claude Sonnet 5.6 scores 63.9% at $0.047.
- A second table gives the reasoning tokens per task and their share of output for each model that reports them.

## Limits

- The 36 cases give one run each. One case moves a score by about 3 points, so models within a few points of each other are not separated.
- Pydantic wrote the expected actions and key points from the staff replies. TutorCruncher's support team did not write them.
- The judges' agreement with people is not measured. The panel includes a model from the same lab as some tested models, as one vote of three. The judge Gemini 4 Carbon scores 63.9% in the table.
- The conversations are one company's, in one product area. The page publishes no outputs or summaries, so a reader cannot check a case.
- The page's scores before 20 December 2026 are not comparable. The page does not give them.
- The page does not mention compute capacity, public compute or California.
