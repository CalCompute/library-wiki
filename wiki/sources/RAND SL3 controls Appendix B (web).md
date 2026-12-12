---
title: RAND SL3 controls Appendix B (web)
type: source
created: 2026-12-05
updated: 2026-12-05
source_count: 1
tags: [C, rand, model-weights, cybersecurity, security-standards, nist-sp-800-53, dataset]
elements: [C]
origin: web
tier: institutional
citable: yes
url: https://raw.githubusercontent.com/RANDCorporation/achieving-AI-model-weight-sl3/main/Appendix-B_SL3-controls-20260616.xlsx
rehost: yes
---

# RAND SL3 controls Appendix B (web)

## Citation

RAND Corporation. "Appendix B. SL3 Controls" of "Achieving AI Model Weight Security Level 3 (SL3)." Excel workbook, one sheet, file dated June 16, 2026. GitHub repository RANDCorporation/achieving-AI-model-weight-sl3, MIT licence (repository LICENSE.txt). https://raw.githubusercontent.com/RANDCorporation/achieving-AI-model-weight-sl3/main/Appendix-B_SL3-controls-20260616.xlsx. Fetched 2026-12-05. Read 2026-12-05. Copy: `raw/web/2026-12-05 RAND SL3 controls Appendix B.xlsx`.

## Bottom line

- The workbook lists the 262 security controls of RAND's Security Level 3 (SL3) standard for artificial intelligence (AI) model weights. They are 140 base controls and 122 control enhancements from NIST SP 800-53.
- Each row gives the NIST control text and discussion, then RAND's "SL3 Enhanced Control Text", which applies the control to model weight systems.
- The controls come from 18 control families. System and Information Integrity has the most rows (37).

## Background

The workbook is Appendix B of the RAND report that the library holds as [RAND Achieving AI Model Weight Security Level 3 (web)](RAND%20Achieving%20AI%20Model%20Weight%20Security%20Level%203%20%28web%29.md). The report says: "the full set of SL3 controls and enhancements is in Appendix B." The National Institute of Standards and Technology (NIST) publishes SP 800-53, a catalogue of security controls. The threat model that maps these controls to attack vectors is [RAND SL3 threat model Appendix A (web)](RAND%20SL3%20threat%20model%20Appendix%20A%20%28web%29.md).

## Key claims

- AC-6 Least Privilege: "Apply least privilege to model weight systems by limiting direct access to the minimum needed for job responsibilities, separating read and read-write access where appropriate, and using time-limited elevation for temporary access only for the minimum time required." (row 13, SL3 Enhanced Control Text)
- CA-8 Penetration Testing: "Conduct penetration testing of model weight infrastructure at an organization-defined frequency, with test scenarios calibrated to realistic OC3-level threats including insider exfiltration of weights, credential compromise of accounts with weight access, supply chain attacks targeting ML frameworks or build pipelines, and API-based model extraction through inference endpoints." (row 52)
- IR-6 Incident Reporting: "Maintain multiple reporting paths so that personnel can escalate without relying on a single channel that may itself be compromised." (row 113)
- PS-3 Personnel Screening: "Screen individuals prior to granting access to model weight systems, using background checks calibrated to the risk level of the position." (row 144)
- SC-7 Boundary Protection: "Enforce network segmentation that isolates model weight infrastructure, including training clusters, checkpoint storage, weight repositories, and inference serving systems, from corporate networks and general-purpose environments." (row 191)
- SC-28 Protection of Information at Rest: "Apply encryption using a strong authenticated cipher at all storage tiers, with keys managed separately from the data they protect." (row 211)

## Evidence and method

A control catalogue with one row for each control. The columns are Number, Control ID, Family, Control Name, NIST 800-53 Control Description, NIST 800-53 Discussion and SL3 Enhanced Control Text. Every row has SL3 text. The NIST text keeps its open parameters, for example "[Assignment: organization-defined frequency]". The rows by family are:

- System and Information Integrity: 37
- System and Communications Protection: 31
- Access Control: 27
- Configuration Management: 25
- Identification and Authentication: 23
- System and Services Acquisition: 23
- Maintenance: 11
- Risk Assessment: 11
- Audit and Accountability: 10
- Personnel Security: 10
- Security Assessment and Authorization: 10
- Awareness and Training: 8
- Supply Chain Risk Management: 8
- Incident Response: 7
- Media Protection: 7
- Physical and Environmental Protection: 7
- Contingency Planning: 5
- Program Management: 2

## Limits

- The workbook gives no author, date or method. The file name gives the date, and the report gives the method.
- The library counts the 122 enhancements as the rows whose Control ID has a number in parentheses, for example "AC-6 (1)". That count agrees with the report.
- The family names in the workbook are in capitals, and two differ from NIST's spelling: "SYSTEMS AND INFORMATION INTEGRITY" and "SYSTEMS AND COMMUNICATION PROTECTION".
- The workbook says nothing about California, SB 53 or CalCompute.
