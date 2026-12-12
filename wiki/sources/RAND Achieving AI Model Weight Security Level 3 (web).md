---
title: RAND Achieving AI Model Weight Security Level 3 (web)
type: source
created: 2026-12-05
updated: 2026-12-05
source_count: 1
tags: [C, rand, model-weights, cybersecurity, security-standards, nist-sp-800-53]
elements: [C]
origin: web
tier: institutional
citable: yes
url: https://www.rand.org/content/dam/rand/pubs/research_reports/RRA4700/RRA4704-1/RAND_RRA4704-1.pdf
rehost: no
---

# RAND Achieving AI Model Weight Security Level 3 (web)

## Citation

Jair Aguirre, Phillip Robertson, Steven F. Comer, Matthew J. Malone and Wesley Hurd. "Achieving AI Model Weight Security Level 3 (SL3)." Research Report RR-A4704-1. RAND Corporation, Center on AI, Security, and Technology, 2026 (row date Aug. 25, 2026). PDF. https://www.rand.org/content/dam/rand/pubs/research_reports/RRA4700/RRA4704-1/RAND_RRA4704-1.pdf. Fetched 2026-12-05. Read 2026-12-05.

## Bottom line

- The report proposes a standard way to reach Security Level 3 (SL3) for artificial intelligence (AI) model weights. It uses 140 standard and 122 supplemental controls from NIST SP 800-53.
- The controls address 31 attack vectors from Operational Capacity 3 (OC3) threats, such as organized cybercrime groups and insider threats.
- RAND says that SL3 can be put in place in 6 to 12 months and should be voluntary in its current form.

## Background

The report builds on RAND's earlier report that defined five security levels, which the library holds as [RAND Securing AI Model Weights (web)](RAND%20Securing%20AI%20Model%20Weights%20%28web%29.md). The National Institute of Standards and Technology (NIST) publishes SP 800-53, a catalogue of security controls. The authors also published an SL3 Risk Mitigation Planner, a threat model and the controls on GitHub. Philanthropic gifts and grants funded the work.

## Key claims

- "RAND SL3 encompasses 140 standard security controls and 122 supplemental controls drawn from NIST SP 800-53 that address 31 high-feasibility attack vectors targeting AI model weights from Operational Capacity 3 (OC3) threats, including organized cybercrime groups and insider threats." (Summary, p. v)
- "Human intelligence threats, including insider threats and extortion represent the top concern of representatives from frontier AI research labs and government." (Summary, p. v)
- "The most severe barriers to implementing AI model weight security are organizational rather than technical, including resource allocation, cross-functional coordination, and balancing security with operational velocity." (Summary, p. v)
- "RAND SL3 is designed for feasible implementation within 6 to 12 months by frontier AI research labs" (Summary, p. v)
- "Since SL3 carries over only a small subset of the total 800-53 controls (262out of 1192), SL3 is a more lightweight standard than 800-53." (Conclusion, p. 18)

## Evidence and method

A research report. The authors built a threat model and mapped each attack vector to NIST SP 800-53 controls. Each control addresses an average of nine attack vectors. They held a one-day workshop in San Francisco in August 2025 with people from frontier AI labs, government and industry groups. Appendix C reviews other AI and cybersecurity standards.

## Limits

- The controls cover enterprise systems that store or process model weights. They do not cover threats above OC3, such as leading state actors.
- The library holds the threat model and the controls from GitHub as [RAND SL3 threat model Appendix A (web)](RAND%20SL3%20threat%20model%20Appendix%20A%20%28web%29.md) and [RAND SL3 controls Appendix B (web)](RAND%20SL3%20controls%20Appendix%20B%20%28web%29.md). It does not hold the planner.
- The About page cites the earlier report as "Nevo, et al., 2025". Later pages and the earlier report itself give 2024.
- RAND does not allow posting of the PDF online, so it is not rehosted.
- The report says nothing about California, SB 53 or CalCompute.
