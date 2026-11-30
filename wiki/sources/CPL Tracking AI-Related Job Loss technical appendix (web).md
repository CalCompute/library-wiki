---
title: CPL Tracking AI-Related Job Loss technical appendix (web)
type: source
created: 2026-11-29
updated: 2026-11-29
source_count: 1
tags: [E, labor-market, unemployment-insurance, ai-exposure, edd, methods]
elements: [E]
origin: web
tier: institutional
citable: yes
url: https://capolicylab.org/wp-content/uploads/2026/06/Technical-Appendix-Tracking-AI-Related-Job-Loss-Using-Unemployment-Insurance-Claims-Data-in-California.pdf
rehost: no
---

# CPL Tracking AI-Related Job Loss technical appendix (web)

## Citation

Hyman, B., von Wachter, T., Herrera, D., Moghadam, R., Morris, J., Motghare, S., and Segal, K. "Technical Appendix: Tracking AI-Related Job Loss Using Unemployment Insurance Claims Data in California." California Policy Lab (CPL), June 2026. https://capolicylab.org/wp-content/uploads/2026/06/Technical-Appendix-Tracking-AI-Related-Job-Loss-Using-Unemployment-Insurance-Claims-Data-in-California.pdf. Cached copy: `.cache/web/2026-11-29 CPL Tracking AI-Related Job Loss technical appendix.md` (original: `.pdf` beside it). Fetched 2026-11-29. Read 2026-11-29.

## Bottom line

- The appendix gives the method behind CPL's June 2026 report on AI-related job loss in California. It describes two measures of AI exposure by occupation and links them to unemployment insurance (UI) claims.
- The potential measure comes from Eloundou et al. (2024). The observed measure comes from the Anthropic Economic Index (Handa et al., 2025). The two measures have a raw correlation of 0.55.
- Its difference-in-differences models are descriptive. The authors say that they are not estimates of the causal effect of ChatGPT-3.5.

## Background

CPL is a research center at the University of California, with sites in Berkeley, Los Angeles and Sacramento. The Labor Market Information Division of the Employment Development Department (EDD) is its partner for this work. The appendix supports the report and the California AI-Unemployment Tracker ([California Policy Lab AI-Unemployment Tracker (web)](California%20Policy%20Lab%20AI-Unemployment%20Tracker%20%28web%29.md)). It has five parts, Appendix A to E, on 26 pages.

## Key claims

- "The report uses two occupational measures of AI exposure which are linked to Unemployment Insurance (UI) claims: Potential and Observed AI exposure." (Appendix A, p. 2)
- "The observed exposure measure assigns AI-exposure scores to occupations based on how frequently the tasks associated with those occupations are completed using Claude, a large language model developed by Anthropic." (Appendix A, II, p. 4)
- "Prior to binning, the two measures exhibit a moderate positive correlation (raw correlation = 0.55)." (Appendix A, III, p. 5)
- "For the geographic analysis, we use California’s 14 Regional Planning Units (RPUs), which correspond to the regions used to organize workforce planning and service delivery under the Workforce Innovation and Opportunity Act (WIOA)." (Appendix B, p. 10)
- "We therefore interpret the coefficients descriptively as an accounting exercise of the normalized monthly differences in UI claims, rather than as statistical estimates of the causal effect of the release of ChatGPT-3.5." (Appendix E, p. 18)
- "The estimates in Figure E1 indicate that in the Bay Area, the difference between high and low AI exposure claims is persistently larger post-ChatGPT-3.5 relative to the omitted month (Nov 2022), and also higher relative to the 2019 baseline difference." (Appendix E, p. 19)
- "This work has been supported (in part) by grant #2510-51111 from the Russell Sage Foundation and with support from The Alfred P. Sloan Foundation (Grant #: G-2025-25158)." (Acknowledgements, p. 25)

## Evidence and method

This is a technical appendix to a research report. It uses EDD UI claims records and the O\*NET task-to-occupation crosswalk. It gives worked examples of each exposure score and robustness figures with other cut-offs. It gives results by age, gender and race or ethnicity, and event-study models from January 2019 to May 2026.

## Limits

- The appendix gives methods and extra results. The main findings are in the June 2026 report, [CPL Tracking AI-Related Job Loss Using UI Claims Data (web)](CPL%20Tracking%20AI-Related%20Job%20Loss%20Using%20UI%20Claims%20Data%20%28web%29.md).
- The observed measure uses Claude conversation logs from December 2024 and January 2025 only. It does not cover other AI tools.
- The models have no standard errors, because each month has one treatment and one comparison observation.
- The appendix does not cover the monthly updates after June 2026.
