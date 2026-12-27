---
title: Pydantic AI Model Registry SQL data analysis leaderboard 2026-12-21 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, pydantic, benchmark, sql, data-analysis, agents, leaderboard]
elements: [A]
origin: web
tier: corporate
citable: yes, attributed
url: https://pydantic.dev/models/benchmarks/sql_data_analysis/
rehost: no
---

# Pydantic AI Model Registry SQL data analysis leaderboard 2026-12-21 (web)

## Citation

Pydantic. "Pydantic AI - SQL data analysis." Model Registry benchmark page, results updated 2026-12-21. https://pydantic.dev/models/benchmarks/sql_data_analysis/. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Pydantic AI Model Registry SQL data analysis leaderboard 2026-12-21 (web).html`, text copy `.cache/web/2026-12-24 Pydantic AI Model Registry SQL data analysis leaderboard 2026-12-21 (web).md`.

## Bottom line

- The page ranks 57 AI models on 10 SQL data analysis tasks: planning public transport journeys from a real timetable. Fourteen models score 100% with tool calling. Seven score 0%. The median is 80%.
- An agent loads timetable files into DuckDB and works out each answer itself. There is no routing tool.
- Pydantic runs the tests itself and publishes the scores under CC BY 4.0.

## Background

Pydantic is a software company. It makes the Pydantic AI agent library and the Pydantic AI Gateway, which gives one API key for many models. The Model Registry lists models with prices, speeds and benchmark scores.

The data is the timetable of the Dresden area's buses, trams, ferries and cable railways (3,655 places, 150 lines). It comes from gtfs.de's feed of DELFI e.V. data, licensed CC BY 4.0, downloaded on 26 November 2026. The questions are about dates from 30 November to 10 December 2026. Pydantic chose these dates to fall after the tested models' training cutoffs.

## Key claims

- "SQL data analysis measures how well an agent analyses raw data with SQL, by planning journeys over a real public transport timetable." (page summary)
- "The files use a format of our own rather than GTFS, so knowing GTFS does not help." (Description)
- "An answer passes when every leg is checked against the timetable and its arrival, or the tour's return, is the optimum, so any optimal journey passes." (Description)
- "In code mode the timetable is mounted read-only in the sandbox and SQL is the only tool, so the agent can load the files and search them in Python; with tool calling the agent also has tools to list and read files." (Description)
- "10 cases, one run each, so the score moves by 10 points per case." (Caveats)
- "The strongest models pass every case: 9 of the 32 models scored 100 with tool calling." (Caveats)

## Evidence and method

A company runs its own benchmark. The page gives "Scores from Pydantic, Our own runs". The 10 cases run from single journeys, such as the earliest arrival, to searches that combine many journeys. These include a meeting point for two people, every journey worth taking in an hour, and tours of several stops, some with opening hours.

The data files use a format of Pydantic's own. They write repeated runs once with a repeat count. They leave out a third of the stop times, which the agent must interpolate by distance. The rows are in no useful order.

The data dictionary states every rule of a journey, such as the walking limit and the time allowed for a change. Each answer also comes with an SVG map. A panel of judges rates the map. The map is not part of the pass.

The results table gives the best result per model, with the tool-calling score and the code-mode score side by side. From the table:

- Scores with tool calling run from 0.0% to 100.0%. Fourteen models score 100.0%, five Claude models, five Gemini models and four GPT models.
- Cost per run runs from $0.015 (DeepSeek V4.1 Flash 1017) to $1.95 (Grok 4.7). Model time per run runs from 36.4 seconds (Gemma 4 31B) to 2,409.4 seconds (DeepSeek V4.1 Flash 1017).
- Some models score far higher in code mode, for example Muse Ember 1.1 (30.0% to 90.0%) and Kimi K2.6 (20.0% to 90.0%). Some score lower, for example GPT-6 Luna (80.0% to 40.0%).
- A second table gives the reasoning tokens per task. It runs from 0 (Nemotron 3.5 Super VL) to 241,324 (Muse Spark 1.3).

## Limits

> ⚠️ Contradiction: the Caveats say "9 of the 32 models scored 100 with tool calling". The page header says it lists 57 models, and the results table gives 100.0% with tool calling to 14 of them (the header reads "Claude Fable 5.1 and 13 more"). The page does not explain the figures 9 and 32.

- With 10 cases and one run each, one case moves a score by 10 points. Models within 10 points of each other are not separated.
- Fourteen models share the top score, so the table does not separate them.
- The task is one narrow kind of data analysis on one city region's timetable. The page does not say how the score relates to other SQL work.
- The cost chart says "56 models have both" a score and a cost, and the table lists 57. One model, MiniMax M3.1 Flash, has no cost per run.
- The page does not mention compute capacity, public compute or California.
