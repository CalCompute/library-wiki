---
url: https://bcp.dof.ca.gov/2425/FY2425_ORG4265_BCP7275.pdf
fetched: 2026-12-22
publisher: "California Department of Finance"
published: 2024-01-09
original: 2026-12-22 BCP 2024-25 Public Health SaPHIRE maintenance and operations.pdf
rehost: yes
---

_Markdown copy of 2026-12-22 BCP 2024-25 Public Health SaPHIRE maintenance and operations.pdf, made 2026-12-22. The original is the authority._
STATE OF CALIFORNIA
Budget Change Proposal - Cover Sheet
DF-46 (REV 07/23)

| Fiscal Year  | Business Unit  | Department                   |     |     |     |
| ------------ | -------------- | ---------------------------- | --- | --- | --- |
| 2024-25      | Number         | Department of Public Health  |     |     |     |
4265
Hyperion Budget Request Name  Relevant Program or Subprogram
| 4265-150-BCP-2024-GB  |     | 4045023 - Infectious Diseases  |     |     |     |
| --------------------- | --- | ------------------------------ | --- | --- | --- |
Budget Request Title
Maintenance and Operations Support for the Surveillance and Public Health Information Reporting
and Exchange (SaPHIRE) System

Budget Request Summary
The California Department of Public Health (CDPH) requests $26.9 million General Fund in 2024-25 for
Maintenance and Operations (M&O) support of the SaPHIRE system.

Requires Legislation (submit required legislation  Code Section(s) to be Added/Amended/Repealed
| with the BCP)  |     |     | N/A  |     |     |
| -------------- | --- | --- | ---- | --- | --- |
☐ Trailer Bill Language
| ☐ Budget Bill Language  |     | ☒ N/A  |     |     |     |
| ----------------------- | --- | ------ | --- | --- | --- |
Does this BCP contain information technology (IT)  Department CIO  Date
| components? ☒ Yes  | ☐ No  |     | John Roussel  |     | 8/30/2023  |
| ------------------ | ----- | --- | ------------- | --- | ---------- |
If yes, departmental Chief Information Officer
must sign.
For IT requests, specify the project number, the most recent project approval document (FSR, SPR,
S1BA, S2AA, S3SD, S4PRA), the approval date, and the total project cost.
Project No.4265-067  Project Approval Document: Project Approval Lifecycle, Stage 2-4 Approval
Approval Date: 10/15/2021 Total Project Cost: N/A

If proposal affects another department, does other department concur with proposal? ☐ Yes ☒ No
Attach comments of affected department, signed and dated by the department director or
designee.

| Prepared By          |     | Date       | Reviewed By       |     | Date       |
| -------------------- | --- | ---------- | ----------------- | --- | ---------- |
| Adrian Barraza       |     | 7/19/2023  | Phoung La         |     | 7/31/2023  |
| Department Director  |     | Date       | Agency Secretary  |     | Date       |
| Susan Fanelli        |     | 8/4/2023   | Julie Souliere    |     | 8/23/2023  |
Department of Finance Use Only

Additional Review:  Capital Outlay  ITCU  FSCU  OSAE  Dept. of Technology
|     | ☐   |   ☐  | ☐   |     |     |
| --- | --- | ---- | --- | --- | --- |
Principal Program Budget Analyst  Date submitted to the Legislature
| Nina Hoang  |     |     | 1/10/2024  |     |     |
| ----------- | --- | --- | ---------- | --- | --- |
1

A. Problem Statement
CDPH's Center for Infectious Diseases (CID) protects the people in California from the threat of
preventable infectious diseases and assists those living with an infectious disease in securing
prompt and appropriate access to healthcare, medications, and associated support services.
The Surveillance and Public Health Information Reporting and Exchange (SaPHIRE) system is a
data exchange system that evolved out of a previous statewide IT platform, the California
COVID Reporting System (CCRS), which was developed in 2020 to increase statewide
capacity to manage extremely high volumes of COVID-19 laboratory data in pandemic
response efforts. SaPHIRE functionality allows for receiving public health data for all
reportable conditions, not just COVID-19, including infectious diseases such as tuberculosis,
measles, HIV, syphilis, and Mpox. Previous Budget Acts have funded the SaPHIRE system up to
the 2023-24 fiscal year, and additional expenditure authority is needed to continue operation
of the SaPHIRE system in 2024-25. Continued Maintenance and Operations (M&O) of the
SaPHIRE system is needed to maintain a timely and accurate statewide health information
exchange system for effective public health surveillance and disease outbreak response, as
well as comply with federal health information data technology requirements.
CDPH collects California constituents’ public health data, including reportable lab results and
case reports from labs and healthcare providers across the United States in accordance with
State regulations. Most lab results are submitted electronically to CDPH through a Health Level
7 (HL7) Electronic Laboratory Reporting (ELR) version 2.5.1 message using a Simple Object
Access Protocol (SOAP) Application Programming Interface (API) gateway. The remaining lab
results are reported manually to CDPH or to the Local Health Jurisdiction (LHJ). The majority of
manual case reports are submitted via the California Reportable Disease Information
Exchange (CalREDIE) web-based interface, known as the Provider Portal, or faxed or emailed
to Local Health Departments (LHDs). In August 2022, CDPH began receiving Electronic Initial
Case Reports (eICR), another type of HL7 message, through CalREDIE for COVID-19 and
incorporated functionality to receive these electronic public health data via the SaPHIRE
system in June 2023. Federal requirements for health data, technology, and interoperability
that healthcare providers report to the public health system using Electronic Case Reporting
(eCR) will increase the number of data submitters and the reportable conditions for HL7 eICR
messaging. The continued M&O of SaPHIRE will allow for the system to support this expansion.
Data Systems Modernization
The cornerstone of public health surveillance and disease response is timely access to current,
complete, accurate, and reliable information, which begins with data collected by
laboratories, healthcare providers and LHDs. COVID-19 exposed limitations in the ability of
CDPH to collect this data. Specifically, CDPH data systems were not able to manage the high
volume of data associated with COVID-19. In addition, there were substantial quality
problems with the data that were collected, including:
• Incomplete fields such as race and ethnicity
• Duplicate reports from laboratories
• Incorrect/incomplete information for accurate patient matching (name, address, date
of birth (DOB), gender)
• Inconsistent use of codes and text labels for laboratory test and result values
• System limitation to ingest and handle rapid surge in lab result submissions
• Architecture limitation that prevents adequate system performance monitoring
2

CDPH did not have sufficient tools to enable holistic monitoring of system performance to
support pre-emptive action to avoid system down-time. Interoperable systems to support local
case investigation, patient and contact education, and contact tracing did not exist.
During the COVID-19 pandemic, extensive upgrades to CDPH data systems were
implemented and new systems were launched to manage large data volumes, facilitate data
flow, support case investigation, and contact tracing data, collect outbreak investigation
data, enable digital exposure notification, provide data automation, and provide advanced
analytic tools. Many of these systems interact with each other, creating a need for strategic
coordination, planning, and maintenance.
Maintenance and Operations (M&O) for the SaPHIRE system is needed to support California’s
continued response to the impact of COVID-19 infections and crucial to support laboratory
and case reporting for over 80 other reportable conditions, including tuberculosis, measles,
HIV, syphilis, and Mpox. This enables California to have better quality, timelier, and more
complete surveillance for infectious diseases and facilitates more rapid and robust response to
current and future infectious disease outbreaks and emergencies.
SaPHIRE System for Electronic Lab and Case Reporting
The California COVID Reporting System (CCRS) was implemented in October 2020 to address
the challenges of managing extremely high volumes of COVID-19 laboratory data that prior
systems could not successfully handle. It also provided upgraded capabilities for managing all
communicable disease laboratory data sent electronically. To maintain this system, CDPH
engaged in a new procurement process in March 2022, resulting in a contract with a new
vendor. The contract term is a three-year M&O agreement (July 2022 through June 2025) with
two 1-year optional extensions (July 2025 through June 2027). A transition between the old
and new vendor was completed on December 31, 2022. CDPH received $26.3 million in 2022-
23 and $30.9 million in 2023-24, providing M&O support for two years. The one-year funding
strategy was designed to allow CDPH to obtain updated M&O costs through the re-
competition and include these costs in a future proposal. As part of the transition, CCRS was
renamed to the SaPHIRE system to recognize that the system receives public health data for
all reportable conditions, not just COVID-19. As part of the 2022-23 M&O BCP, CDPH received
position authority and funding for four positions. Three of the four IT positions have been filled
and the remaining position is in the final stages of the recruitment process. Challenges in hiring
include a limited number of qualified applicants which required the remaining positions to be
re-posted.
With these improvements and progress towards data modernization, the great majority of
public health data related to disease reporting are submitted electronically and managed by
the SaPHIRE system rather than faxes or manual data entry. More than 350 entities are
connected directly to this system and submit results on behalf of thousands of entities. These
entities include healthcare providers, Health Care Organizations (HCOs) and laboratories that
report their own public health data, and aggregators or hubs that report on behalf of multiple
providers and laboratories. Incoming public health data are compared against existing results
and reports to identify, match, and remove duplicate records. Processed public health data
are transferred to CDPH's Enterprise Rhapsody Gateway for routing to downstream public
health systems, including CalREDIE, Occupational Health Branch, Office of AIDS, Los Angeles,
and San Diego County disease surveillance systems. Data processed through the SaPHIRE
system are used to monitor reportable conditions, including infectious disease and testing
trends.
3

Resource History – Center for Infectious
Diseases (CID)
(Dollars in thousands)

CID
|     | 2018-19  |     | 2019-20  |     | 2020-21  |     | 2021-22  |     |     | 2022-23  |     | 2023-24  |
| --- | -------- | --- | -------- | --- | -------- | --- | -------- | --- | --- | -------- | --- | -------- |
Budget
Authorized
|     | $43,670  |     | $49,473  |     | $49,754  |     | $52,292  |     | $387,785  |     |     | $341,776  |
| --- | -------- | --- | -------- | --- | -------- | --- | -------- | --- | --------- | --- | --- | --------- |
Expenditures
Actual
|     | $42,577  |     | $42,545  |     | $45,434  |     | $52,100  |     | $ 344,253  |     |     | $341,776*  |
| --- | -------- | --- | -------- | --- | -------- | --- | -------- | --- | ---------- | --- | --- | ---------- |
Expenditures
| Revenues  | 0   |     |     | 0   |     | 0   |     | 0   |     | 0   |     | 0   |
| --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Authorized
|     | 346  |     | 326.4  |     | 354.8  |     |     | 419.0  |     | 584.0  |     | 592.3  |
| --- | ---- | --- | ------ | --- | ------ | --- | --- | ------ | --- | ------ | --- | ------ |
Positions
Filled
|     | 346  |     | 326.4  |     | 354.8  |     |     | 365.3  |     | 452.5  |     | TBD*  |
| --- | ---- | --- | ------ | --- | ------ | --- | --- | ------ | --- | ------ | --- | ----- |
Positions
| Vacancies  | 0   |     |     | 0   |     | 0   |     | 53.7  |     | 131.5  |     | TBD*  |
| ---------- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | ------ | --- | ----- |
*Projected expenditures are reported. Projected positions and vacancies are not yet final.
Workload History

Workload Measure  2018-19  2019-20  2020-21  2021-22  2022-23  2023-24*
|     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Messages received
and successfully
2 million  7.35 million  67.9 million  99.7 million  38.6 million  38.6 million
processed (Lab
results)
|     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Messages received
| and successfully  |     | 0   |     | 0   |     | 0   |     | 0   |     | 219,108  |     | 395,000  |
| ----------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- | -------- |
processed (eICRs)
|     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Submitters sending
| public health data  |     | 430  |     | 564  |     | 4,939  |     | 5,536  |     | 1,663  |     | 1,663  |
| ------------------- | --- | ---- | --- | ---- | --- | ------ | --- | ------ | --- | ------ | --- | ------ |
(Lab)
|     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Submitters sending
| public health data  |     | 0   |     | 0   |     | 0   |     | 0   |     | 802  |     | 1,000  |
| ------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | ------ |
(eCR)
|     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Data Quality issues
|     |     | 0   |     | 0   |     | 355  |     | 650  |     | 349  |     | 400  |
| --- | --- | --- | --- | --- | --- | ---- | --- | ---- | --- | ---- | --- | ---- |
resolved
*2023-24 figures are estimates.
B.  Justification
SaPHIRE Overview: Public Health Data Exchange and Surveillance for Disease Outbreak
Response
The SaPHIRE system is a core element of the system that CDPH uses to collect public
health data on all reportable diseases.  The SaPHIRE system enables CDPH to receive
electronic data messages from laboratories, health care organizations and other
data submitters. This system is critical to infectious disease prevention and control
4

efforts, including for COVID-19, as well as preparedness for future pandemic and
emergency response.
The SaPHIRE system supports CDPH‘s need for a non-proprietary message gateway for
the frontline ingestion of public health data for all reportable disease conditions,
including COVID-19. The system requires resources to remain scalable to support
additional data sources, data volumes and data types to support the public health
response to outbreaks, pandemics and other potential health threats. This has
become even more important with increasing data volumes not only from COVID-19,
but the increasing demands of newly reporting negative and positive lab tests for
other infectious diseases such as influenza and RSV. Data processing requirements
include data validation, normalization, and de-duplication so that epidemiologists
and public health professionals have access to accurate, consistent, and high-quality
data. Processed public health data must be transmitted on a continuous flow to CDPH
to be routed to downstream disease surveillance systems.
The SaPHIRE system also provides access to the raw public health data submitted
from labs and healthcare providers for validation and troubleshooting, tracks
submitter information, audits details of incoming data, and provides tracking metrics,
including for duplicate messages and processed messages. Lastly, the SaPHIRE system
requests support to continue critical functions to manage, notify and immediately
respond to system alerts and incidents – including system issues, data anomalies, data
processing disruptions, system outages or high-priority incidents.
M&O services for the SaPHIRE system include system operations, system monitoring,
and ensuring compliance with the latest security and privacy policies, including
vulnerability monitoring, intrusion detection, and firewall management. In addition,
CDPH governance processes provide opportunities to review, prioritize, and approve
system improvement requests to meet the evolving needs of CDPH and downstream
systems pertaining to data collection, data validation, and reporting and analytics
capabilities. The CDPH governance review process verifies that changes to the
SaPHIRE system align with the CDPH strategic vision, CDPH architecture and security
requirements, and comply with State M&O and PAL requirements. Approved
changes are managed within the product backlog and are addressed during the
sprint planning meetings. The vendor supports user story development, backlog
grooming, sprint planning, design, development, testing, training, and
implementation tasks.
The requested funding is categorized with additional details below:
SaPHIRE System Maintenance and Operations (M&O)
Of the $26.9 million requested in 2024-25, $26.3 million is for technology service
contracts, software licenses and interdepartmental services and $622,000 is for
personnel costs to support redirected staff. This request is essential for technology
services, cloud hosting, software licenses, and informatics to support Maintenance
and Operations (M&O) of the SaPHIRE system. In addition, these resources will support
integration and critical data exchange between the SaPHIRE system and other core
CDPH systems. Additional funding for M&O will be requested through a future
proposal for 2025-26.
Information Technology Services Division SaPHIRE Operations and Management Support
(Funding only):
5

CDPH’s Information Technology Services Division (ITSD) is requesting funding of
$622,000 in 2024-25 for three existing positions which have been permanently
redirected to provide SaPHIRE operations management and support. These positions
were temporarily funded through COVID response funds which have expired. These
resources monitor SaPHIRE system availability; review SaPHIRE Incidents and
resolutions; review Help Desk processes and reports; review Root Cause Analysis for all
priority 1 and priority 2 incidents and verify that corrective measures are implemented;
participate in scrum ceremonies; monitor releases; submit change requests to the
CDPH Change Control Board (CCB) for approval; and provide updates at the daily
CCB meetings. The team also supports CDPH and vendor management to manage
and oversee system operations; and review Monthly Status Reports, Deliverables, and
Work Products to verify that contractual requirements are met.
ITSD Staff Positions
SaPHIRE Operations and Management Support
FY2024-25
Information Technology Associate 1.0
Information Technology Specialist I 1.0
Information Technology Specialist II 1.0
TOTAL (Funding Only) 3.0
C. Departmentwide and Statewide Considerations
This proposal aligns with several state priorities:
1. SMARTER Plan, introduced in February 2022 to transition the State to the next
phase of the COVID-19 response by outlining key activities, building on
lessons learned throughout the pandemic, and leveraging those lessons that
can be adapted to future emergency response activities. One element of
the SMARTER plan is Awareness of health threats, which the SaPHIRE system
supports by greatly improving the CDPH’s ability to collect timely lab and
case report data from cases and exposed contacts. CDPH is updating this
plan to address broader strategies and response to respiratory and infectious
disease threats, and the SaPHIRE system is a fundamental part of ongoing
strategies.
2. CDPH 2019-2022 Public Health Strategic Map: CDPH’s Strategic Map sets forth
the department’s Mission, Vision, and Strategic direction. This proposal is
consistent with the following objectives in the 2019 to 2022 Public Health
Strategic Map:
• Protect the public’s health by strengthening the foundational public
health and health care infrastructure at the state and local levels to
enhance California’s resilience to current and emerging health threats,
respond effectively to health threats and emergencies, and upgrade
capacity and capability of laboratory testing; and
• Promote health and wellness to prevent disease and injury and foster
vibrant, resilient, and prosperous communities by implementing innovative
prevention strategies, improving statewide health outcomes by advancing
protective measures and reducing risk and elevating public awareness of
key health messages.
6

3. California Health and Human Services Agency guiding principles to
advance data- driven and person-centered services statewide to
advance a California for All by driving action to address the health needs
of our most vulnerable communities and populations; and
4. Governor Gavin Newsom’s policies to envision a healthy California for All and
promote healthy lifestyles for individuals and families; reducing or eliminating
health disparities while promoting health equity, including for vaccine
preventable diseases; being ready for future emerging infectious diseases; and
harnessing data systems to accomplish these goals.
D. Outcomes and Accountability
Since the beginning of the COVID-19 pandemic, CDPH has provided situational
awareness requiring several epidemiologic and surveillance functions for local, state,
and federal public health partners, as well as CDPH and California Health and Human
Services leadership, with the overall outcome of reduced morbidity and mortality from
COVID-19 and reduced health inequities in Californians. This request will enable CDPH
to support data and technology platforms for improved data collection, integration,
and data sharing with LHDs, streamlined public communication, and enhanced
disease investigation. The data collected will enable analyses of health disparities and
will be used to guide response activities and new policies to reduce morbidity and
mortality, as well as social and economic disruption. These outcomes were not
possible with the previous outdated data systems and modes of submission from
submitters. The SaPHIRE system is critical in the management of the ongoing impacts
of COVID-19 short- and long-term disease, and modernization of control efforts
needed for other reportable diseases. This new funding will maintain the licensing and
staffing of the SaPHIRE system to sustain the data flow to other public health systems
including CalREDIE, CalCONNECT, Occupational Health Branch, Office of AIDS, Los
Angeles, and San Diego County disease surveillance systems. CDPH tracks key
metrics of performance for the SaPHIRE system, including the number of messages
received and processed, data quality issues resolved, and the number of submitters
sending public health data.
Projected Outcomes of the SaPHIRE System
Workload Measure 2023-24 2024-25 2025-26 2026-27 2027-28 2028-29
Messages received and
successfully processed 38.6 million 38.6 million 38.6 million 38.6 million 38.6 million 38.6 million
(Lab results)
Messages received and
successfully processed 395,000 705,000 1.3 million 1.6 million 2.0 million 2.6 million
(eICRs)
Submitters sending public
1663 1663 1663 1663 1663 1663
health data (Lab)
Submitters sending public
1,000 1,250 1,567 1,958 2,448 3,060
health data (eCR)
Data quality issues
400 400 400 400 400 400
resolved
E. Implementation Plan
7

Activity Timeline
Maintain current operations at approved July 2024-June 2025
levels
F. Supplemental Information (If Applicable)
Attachment A: Fiscal Detail Sheet
8

BCP Fiscal Detail Sheet
BCP Title: Maintenance and Operations Support for the Surveillance and Public Health
BR Name: 4265-150-BCP-2024-GB
Information Reporting and Exchange (SaPHIRE) System
FY24 (dollars in thousands)
Budget Request Summary
|     |     |     | CY  |     | BY  |     | BY+1  |     | BY+2  |     | BY+3  |     | BY+4  |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | ----- | --- | ----- | --- | ----- |
Salaries and Wages
| Earnings - Temporary Help  |     |     | 0   |     | 331   |     | 0   |     | 0   |     | 0   |     | 0   |
| -------------------------- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
| Total Salaries and Wages   |     |     | $0  |     | $331  |     | $0  |     | $0  |     | $0  |     | $0  |
| Total Staff Benefits       |     |     | 0   |     | 198   |     | 0   |     | 0   |     | 0   |     | 0   |
| Total Personal Services    |     |     | $0  |     | $529  |     | $0  |     | $0  |     | $0  |     | $0  |
|                            |     |     |     |     |       |     |     |     |     |     |     |     |     |
Operating Expenses and Equipment
| 5301  | -  General Expense                         |     | 0   |         | 18  |     | 0   |     | 0   |     | 0   |     | 0   |
| ----- | ------------------------------------------ | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 5302  | -  Printing                                |     | 0   |         | 6   |     | 0   |     | 0   |     | 0   |     | 0   |
| 5320  | -  Travel: In-State                        |     | 0   |         | 24  |     | 0   |     | 0   |     | 0   |     | 0   |
| 5322  | -  Training                                |     | 0   |         | 3   |     | 0   |     | 0   |     | 0   |     | 0   |
| 5340  | -  Consulting and Professional Services -  |     |     |         |     |     |     |     |     |     |     |     |     |
|       |                                            |     | 0   | 26,278  |     |     | 0   |     | 0   |     | 0   |     | 0   |
External
| 5342                                    | -  Departmental Services  |     | 0   |          | 42  |     | 0   |     | 0   |     | 0   |     | 0   |
| --------------------------------------- | ------------------------- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Total Operating Expenses and Equipment  |                           |     |     | $26,371  |     |     |     |     |     |     | $0  |     | $0  |
|                                         |                           |     | $0  |          |     |     | $0  |     | $0  |     |     |     |     |
| Total Budget Request                    |                           |     | $0  | $26,900  |     |     | $0  |     | $0  |     | $0  |     | $0  |
Fund Summary
| Fund Source - State Operations  |                  |     |     |     |         |     |     |     |     |     |     |     |     |
| ------------------------------- | ---------------- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0001                            | -  General Fund  |     |     |     |         |     |     |     |     |     |     |     |     |
|                                 |                  |     | 0   |     | 26,900  |     | 0   |     | 0   |     | 0   |     | 0   |
Total State Operations Expenditures  $0  $26,900  $0  $0  $0  $0
| Total All Funds  |     |     |     | $26,900  |     |     |     |     |     |     |     |     |     |
| ---------------- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|                  |     |     | $0  |          |     |     | $0  |     | $0  |     | $0  |     | $0  |
Program Summary
| Program Funding     |                         |     |     |          |         |     |     |     |     |     |     |     |     |
| ------------------- | ----------------------- | --- | --- | -------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4045023             | -  Infectious Diseases  |     | 0   |          | 26,900  |     | 0   |     | 0   |     | 0   |     | 0   |
| Total All Programs  |                         |     | $0  | $26,900  |         |     | $0  |     | $0  |     | $0  |     | $0  |

9

BR Name: 4265-150-BCP-
BCP Title: Maintenance and Operations Support for the Surveillance and Public Health
Information Reporting and Exchange (SaPHIRE) System  2024-GB
Personal Services Details                                                                                                         ( d  o  llars in thousands)

| Salaries and Wages  |                    | CY   |     |     | BY   | BY+1   |     | BY+2   |     | BY+3   |     | BY+4   |     |
| ------------------- | ------------------ | ---- | --- | --- | ---- | ------ | --- | ------ | --- | ------ | --- | ------ | --- |
| TH00                | -  Temporary Help  |      | 0   |     | 331  |        | 0   |        | 0   |        | 0   |        | 0   |
Total Salaries and Wages    $0    $331    $0    $0    $0    $0
|     |     |     |     |     |     |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Staff Benefits
| 5150900               | -  Staff Benefits - Other  |     | 0   |     | 198   |     | 0   |     | 0   |     | 0   |     | 0   |
| --------------------- | -------------------------- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
| Total Staff Benefits  |                            |     | $0  |     | $198  |     | $0  |     | $0  |     | $0  |     | $0  |
Total Personal Services    $0    $529    $0    $0    $0    $0

10
