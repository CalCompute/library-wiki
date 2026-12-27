---
title: Trayo Where the frontier AI labs went to college data (web)
type: source
created: 2026-12-26
updated: 2026-12-26
source_count: 1
tags: [E, workforce, ai-labs, universities, california, dataset]
elements: [E]
origin: web
tier: corporate
citable: yes, attributed
url: https://www.trayo.ai/research/ai-lab-colleges.csv
rehost: yes
---

# Trayo Where the frontier AI labs went to college data (web)

## Citation

Trayo Research. "Where the frontier AI labs went to college," data file (CSV). Trayo. Published 2026-09-02. https://www.trayo.ai/research/ai-lab-colleges.csv. License: CC BY 4.0.

Fetched 2026-12-25. Read 2026-12-26. Copy: [`raw/web/2026-12-25 Trayo Where the frontier AI labs went to college data.md`](../../raw/web/2026-12-25%20Trayo%20Where%20the%20frontier%20AI%20labs%20went%20to%20college%20data.md) (original: `.csv` beside it). The article that explains the data is [Trayo Where the frontier AI labs went to college (web)](Trayo%20Where%20the%20frontier%20AI%20labs%20went%20to%20college%20%28web%29.md).

## Bottom line

- The file gives the counts behind Trayo's study of where employees of five AI labs went to college. It has 98 rows in three datasets.
- The `top_15_colleges` dataset gives people by college and lab. Stanford has 1,188 people across the five labs and UC Berkeley has 1,060.
- The file has no notes. Read it with the article for the method and limits.

## Background

Trayo published the file under a CC BY 4.0 license. The article says to reuse it "with a link back to this page". The three datasets are `top_15_colleges` (75 rows), `signature_pipelines` (15 rows) and `outside_qs_cs_top_50` (8 rows). The five labs are Anthropic, OpenAI, Google DeepMind, xAI and Thinking Machines Lab.

## Key claims

- The column header reads "| dataset | college | lab | people | total_across_five_labs | index_vs_expected |". (header row)
- "| top_15_colleges | Stanford | OpenAI | 535 | 1188 |". Stanford has 535 people at OpenAI of 1,188 across the five labs. (top_15_colleges)
- "| top_15_colleges | UC Berkeley | OpenAI | 466 | 1060 |". UC Berkeley has 466 people at OpenAI of 1,060. (top_15_colleges)
- "| top_15_colleges | UCLA | OpenAI | 177 | 395 |". UCLA totals 395. (top_15_colleges)
- "| signature_pipelines | San Jose State University | OpenAI | 71 | 116 | 1.57 |". The 1.57 is the college's concentration at OpenAI against its share across all five labs. (signature_pipelines)
- "| outside_qs_cs_top_50 | Cal Poly San Luis Obispo | All five labs | 102 | 102 |". (outside_qs_cs_top_50)

## Evidence and method

This is a plain data table. Each row gives a count of current employees who studied at a college and now work at a lab. The `index_vs_expected` column holds the concentration ratio for the signature-pipeline rows only. The article gives the method: public profile data, a snapshot of August 2026, and each person counted once per college.

## Limits

- The file has no definitions. The columns need the article to read.
- Colleges can appear at two labs, and a person who studied at two colleges counts at both. College totals do not add to a distinct headcount.
- Counts run high where staff left without updating profiles. The article puts this at about 15 to 20 per cent at OpenAI.
- The file covers five labs. It gives no data on staff location.
- The article names "Sharif Univ. of Technology" while the file names "Sharif University (Iran)".
