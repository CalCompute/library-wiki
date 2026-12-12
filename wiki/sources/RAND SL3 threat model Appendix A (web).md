---
title: RAND SL3 threat model Appendix A (web)
type: source
created: 2026-12-05
updated: 2026-12-05
source_count: 1
tags: [C, rand, model-weights, cybersecurity, security-standards, nist-sp-800-53, dataset]
elements: [C]
origin: web
tier: institutional
citable: yes
url: https://raw.githubusercontent.com/RANDCorporation/achieving-AI-model-weight-sl3/main/Appendix_A_MW-Standards-Threat-Model-20260616.xlsx
rehost: yes
---

# RAND SL3 threat model Appendix A (web)

## Citation

RAND Corporation. "Appendix A. SL3 Threat Model" of "Achieving AI Model Weight Security Level 3 (SL3)." Excel workbook, one sheet ("SL3 Threat Model"), file dated June 16, 2026. GitHub repository RANDCorporation/achieving-AI-model-weight-sl3, MIT licence (repository LICENSE.txt). https://raw.githubusercontent.com/RANDCorporation/achieving-AI-model-weight-sl3/main/Appendix_A_MW-Standards-Threat-Model-20260616.xlsx. Fetched 2026-12-05. Read 2026-12-05. Copy: `raw/web/2026-12-05 RAND SL3 threat model Appendix A.xlsx`.

## Bottom line

- The workbook is the threat model of RAND's Security Level 3 (SL3) standard for artificial intelligence (AI) model weights. It lists 31 attack vectors in nine attack categories.
- Each vector has a feasibility score for Operational Capacity 3 (OC3) attackers. It also has the NIST SP 800-53 controls that mitigate it, by control family.
- A last row, "Foundational", lists controls that the report calls "foundational or security-enabling" rather than tied to a threat.

## Background

The workbook is Appendix A of the RAND report that the library holds as [RAND Achieving AI Model Weight Security Level 3 (web)](RAND%20Achieving%20AI%20Model%20Weight%20Security%20Level%203%20%28web%29.md). The report says only that the file "can be accessed via our home page." Appendix B, the controls, is [RAND SL3 controls Appendix B (web)](RAND%20SL3%20controls%20Appendix%20B%20%28web%29.md). The report says that the authors kept the feasibility scores of the earlier report, [RAND Securing AI Model Weights (web)](RAND%20Securing%20AI%20Model%20Weights%20%28web%29.md).

## Key claims

- The nine attack categories are "Running Unauthorized Code", "Compromising Existing Credentials", "Undermining the Access Control System Itself", "Bypassing Primary Security System Altogether", "AI-Specific Attack Vectors", "Nontrivial Access to Data or Networks", "Unauthorized Physical Access to Systems", "Supply Chain Attacks" and "Human Intelligence". (column Attack Category)
- The AI-specific vectors are "Discovering existing vulnerabilities in the ML stack", "Intentional ML supply chain compromise", "Prompt-triggered code execution" and "Model distillation". (column Model Weights Attack Vector (MWAV))
- Two vectors have the highest OC3 feasibility, 5.0: "Social engineering" and "Expanding illegitimate access (e.g., escalating privileges)". (column OC3 Feasibility)
- Two vectors have the lowest, 1.0: "Candidate placement" and "Organizational leverage attacks". (column OC3 Feasibility)
- "Malicious placement of portable devices" draws on 13 control families, the most of any vector. "Prompt-triggered code execution" draws on 2. (column # of contributing control families)
- "\* = including all applicable supplemental controls enumerated in SL3 [e.g., AC-6\* in Column "Access Control (AC)" --> AC-6 (1), AC-6 (2), AC-6 (5), AC-6 (7), AC-6 (9), AC-6 (10)]" (note row)

## Evidence and method

A data table with one row for each attack vector. The first columns are the attack category, the vector and the OC3 feasibility score. Next are 18 columns of mitigating SL3 base controls, one for each NIST SP 800-53 control family. The last column counts the contributing families. The report explains the method: the 31 vectors carry over from the 2024 report, and the authors added the foundational row.

## Limits

- The workbook does not explain the feasibility scale. The report and the 2024 report define it.
- An empty cell shows as "NaN" in the Markdown copy.
- The threat model covers OC3 attackers only, not leading state actors.
- The workbook says nothing about California, SB 53 or CalCompute.
