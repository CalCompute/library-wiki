---
title: Quantifying UK Compute User Demand 2026 (web)
type: source
created: 2026-12-26
updated: 2026-12-26
source_count: 1
tags: [A, D, uk, compute-demand, survey, sovereign-compute, power-demand, airr, technopolis]
elements: [A, D]
origin: web
tier: institutional
citable: yes, attributed
url: https://assets.publishing.service.gov.uk/media/6b084f5444b16eb36a9dbff4/quantifying-uk-compute-user-demand.pdf
rehost: no
---

# Quantifying UK Compute User Demand 2026 (web)

## Citation

Rosemberg, Cristina; Murray, Aphra; Holmes, Alexander; Kajaria, Shrishti; Cook, Todd; Young, Sophie. *Quantifying UK Compute User Demand: Final Report*. Technopolis Group, for the UK Department for Business, Innovation, Science and Trade (BIST, formerly the Department for Science, Innovation and Technology). Report dated October 2026; published on GOV.UK 2026-11-26.

https://assets.publishing.service.gov.uk/media/6b084f5444b16eb36a9dbff4/quantifying-uk-compute-user-demand.pdf. The consortium's wiki fetched it 2026-12-26. Read 2026-12-26. The copy is not rehosted. The report has no DOI.

## Bottom line

- The report estimates current UK demand for compute for artificial intelligence (AI) research at 33 to 40 billion H100-equivalent GPU hours a year. It converts this to 5.1 to 6.1 gigawatts (GW) of electrical demand.
- It projects demand to 2030 and 2031 under three growth rates. It puts the "sovereign" share, which must run on UK-hosted systems, at about 76 percent of projected demand.
- It finds that national facilities meet about 15 percent of current demand. Industry users take 11.5 percent of their compute time from national facilities.

## Background

BIST commissioned Technopolis, with London Economics and an expert adviser, to quantify UK demand for high-performance compute (HPC) for AI. The study covers academia, industry and the public sector. It uses a user survey (January 2026, open one month), a bibliometric analysis of UK publications from OpenAlex, and a demand model. The report states that it does not cover frontier model training and does not address supply. Related library pages on UK provision include [UK AI Research Resource publication page (web)](UK%20AI%20Research%20Resource%20publication%20page%20%28web%29.md) and [UK Future of Compute review 2023 (web)](UK%20Future%20of%20Compute%20review%202023%20%28web%29.md).

## Key claims

- "Current demand for compute is estimated at 33-40 billion H100-equivalent GPU hours per year" (Executive Summary)
- "In power terms, this translates to 5.1 – 6.1 GW of electrical demand, or roughly 12% of UK peak electricity demand and 5% of current UK installed electricity generation capacity." (Executive Summary)
- "This study is not about frontier AI model training." (Section 1.2)
- "Approximately 15% of current UK advanced compute demand is currently met through national facilities." (Section 3.2)
- "Industrial use of national facilities remains low at 11.5% of total compute time." (Section 3.2)
- "AIRR access is limited to start-ups and SMEs, with the understanding that larger companies likely have private access to clusters." (Section 3.2)
- "Around two-thirds of respondents (69%) described their workloads as fully or mostly dependent on their current GPU manufacturer" (Section 3.2)
- "sovereign demand accounts for approximately 76% of total projected compute demand." (Section 5.2.2)

## Evidence and method

This is a commissioned consultancy report. The survey did not take a sampling approach. It drew 229 responses by the report's own count, and 118 usable GPU-hour answers after cleaning. The authors scaled responses to UK totals with estimated user populations: about 47,000 industry users, and between about 22,000 and 62,000 academic users.

Power figures use an H100-equivalent draw of 700 W per card, an idle-time adjustment (respondents reported about 27 percent idle time) and a whole-system multiplier. Future GPU-hour demand uses three growth rates (50, 75 and 100 percent a year). Sovereign demand uses each sector's stated need for Trusted Research Environments (TREs). A technical annex and a dashboard hold the full calculations, and this copy does not include them.

## Limits

- The authors state that the sample "may be skewed towards more intensive users" and "may overstate average demand". The public sector result rests on six respondents.
- Response counts differ inside the report: 229 in section 2.2.2, 230 in Table 1 and 231 in section 2.2.5.
- The report treats the sovereign figure with caution. It says TRE use is a proxy, and that industry and public sector samples are small.
- The report does not address how demand is met. It does not cost any supply option.

> ⚠️ Contradiction: The Executive Summary says that under the most likely scenario UK demand "is expected to reach up to 1,142 billion GPU hours by 2031". Section 4.1 gives 1,142 billion as the high-growth figure, with a medium projection of 586 billion GPU hours and a low projection of 271 billion.

- The Markdown copy is a PDF conversion. Figures are not in the text. The conversion joins the running footer with the page number, so the footer shows "11" for page 1.
