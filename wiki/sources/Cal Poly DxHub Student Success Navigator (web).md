---
title: Cal Poly DxHub Student Success Navigator (web)
type: source
created: 2026-12-21
updated: 2026-12-21
source_count: 1
tags: [A, E, csu, cal-poly, ai-summer-camp, aws, student-project, campus-ai, retrieval, california]
elements: [A, E]
origin: web
tier: institutional
citable: yes, attributed
url: https://dxhub.calpoly.edu/ai-summer-camp-archive/2026-csu-ai-summer-camp-projects/student-success-navigator-csu
rehost: no
---

# Cal Poly DxHub Student Success Navigator (web)

## Citation

Cal Poly Digital Transformation Hub (DxHub), California Polytechnic State University, San Luis Obispo. "Team: Student Success Navigator," 2026 CSU AI Summer Camp Projects. 2026. The page gives no month.

https://dxhub.calpoly.edu/ai-summer-camp-archive/2026-csu-ai-summer-camp-projects/student-success-navigator-csu. The consortium's wiki fetched it 2026-12-21. Read 2026-12-21.

Not rehosted. The file stays in the local cache: `.cache/web/2026-12-21 Cal Poly DxHub Student Success Navigator.html` (Markdown copy beside it). Read the original at the address above.

## Bottom line

- Four students from three California State University (CSU) campuses built "Sammy," an AI assistant. It routes San Jose State University students to campus support offices.
- The tool runs on Amazon Web Services (AWS). It uses a retrieval index over more than 800 official San Jose State pages and a Claude Sonnet 4.6 model through Amazon Bedrock.
- A fixed keyword check for crisis terms runs before any AI processing and sends the student to emergency contacts.

## Background

The page is one team's entry in the 2026 CSU AI Summer Camp project archive. The DxHub describes itself as a strategic relationship with AWS. It calls itself the world's first cloud innovation center supported by AWS on a University campus. The team's participants are students at CSU Monterey Bay, San Jose State and CSU Long Beach. The page gives a recording, slides and a code repository as links.

## Key claims

- "opportunity-rich but navigation-poor" (Problem)
- "a conversational AI triage assistant called Sammy for San Jose State that routes students to campus resources by interpreting natural-language questions" (Technical Solution)
- "crisis keywords like suicide, self-harm, or assault are matched deterministically before any AI processing" (Technical Solution)
- "enabling semantic search across 800+ official SJSU pages" (Technical Solution)
- "Converse API with Claude Sonnet 4.6 models" (Technical Solution)
- "authentication is not yet connected to the chat interface" (Technical Solution)
- "is the world’s first cloud innovation center supported by AWS on a University campus" (About the DxHub)

## Evidence and method

- A project description written by the hub that hosted the team. It describes a prototype built in a summer program. It reports no test results, no user numbers and no cost.
- The stack has an Astro and React front end and a FastAPI back end. Campus documents sit in Amazon S3. Amazon Bedrock Knowledge Bases, Amazon Titan Text Embeddings and Amazon OpenSearch Serverless index them.
- The model answers through a structured tool call. The page says this keeps answers grounded in text from official pages, with citation cards.

## Limits

- The page does not say that San Jose State has adopted the tool. It gives no compute, hosting or usage cost.
- The page names AWS services and one model family. It does not compare other providers.
- The page is the hub's account of its own program, so a report that uses it names the hub.
- Another university cloud innovation center page in this library: [Pitt Cloud Innovation Center page (web)](Pitt%20Cloud%20Innovation%20Center%20page%20%28web%29.md).
