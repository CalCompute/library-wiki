---
url: https://bcp.dof.ca.gov/2526/FY2526_ORG4265_BCP8007.pdf
fetched: 2026-12-22
publisher: "California Department of Finance"
published: 2025-01-10
original: 2026-12-22 BCP 2025-26 Public Health SaPHIRE maintenance and operations.pdf
rehost: yes
---

_Markdown copy of 2026-12-22 BCP 2025-26 Public Health SaPHIRE maintenance and operations.pdf, made 2026-12-22. The original is the authority._
STATE OF CALIFORNIA
Budget Change Proposal - Cover Sheet
DF-46 (REV 07/23)

| Fiscal Year  | Business Unit  | Department                   |     |     |
| ------------ | -------------- | ---------------------------- | --- | --- |
| 2025-26      | Number         | Department of Public Health  |     |     |
4265
Hyperion Budget Request Name  Relevant Program or Subprogram
| 4265-155-BCP-2025-GB  |     | 4045023-Infectious Diseases  |     |     |
| --------------------- | --- | ---------------------------- | --- | --- |
Budget Request Title
Maintenance and Operations Support for the Surveillance and Public Health Information Reporting
and Exchange (SaPHIRE) System
Budget Request Summary
The California Department of Public Health (CDPH) requests 15.0 positions and $27.0 million General
Fund in 2025-26, $20.4 million in 2026-27, and $16.3 million in 2027-28 and ongoing for Maintenance
and Operations (M&O) support of the Surveillance and Public Health Information Reporting and
Exchange (SaPHIRE) system.
Requires Legislation (submit required legislation  Code Section(s) to be Added/Amended/Repealed
| with the BCP)  |     |     | N/A  |     |
| -------------- | --- | --- | ---- | --- |
☐ Trailer Bill Language

☐ Budget Bill Language                 ☒ N/A
Does this BCP contain information technology (IT)  Department CIO  Date
| components?  ☒ Yes  | ☐ No  |     |               |            |
| ------------------- | ----- | --- | ------------- | ---------- |
|                     |       |     | John Roussel  | 7/19/2024  |
If yes, departmental Chief Information Officer
must sign.
For IT requests, specify the project number, the most recent project approval document (FSR, SPR,
S1BA, S2AA, S3SD, S4PRA), the approval date, and the total project cost.
Project No.4265-067  Project Approval Document: Project Approval Lifecycle, Stage 2-4 Approval
Approval Date: 10/15/2021 Total Project Cost: N/A
If proposal affects another department, does other department concur with proposal?  ☐ Yes  ☒ No
Attach comments of affected department, signed and dated by the department director or
designee.
| Prepared By          |     | Date       | Reviewed By       | Date       |
| -------------------- | --- | ---------- | ----------------- | ---------- |
| Adrian Barraza       |     | 7/10/2024  | Phoung La         | 7/25/2024  |
| Department Director  |     | Date       | Agency Secretary  | Date       |
| Susan Fanelli        |     | 7/30/2024  | Julie Souliere    | 9/3/2024   |
Department of Finance Use Only
Additional Review:   Capital Outlay  ☒ ITCU    FSCU    OSAE  ☒ Dept. of Technology
|     | ☐   | ☐   | ☐   |     |
| --- | --- | --- | --- | --- |
Principal Program Budget Analyst  Date submitted to the Legislature
| Nina Hoang  |     |     | 1/10/2025  |     |
| ----------- | --- | --- | ---------- | --- |
|             |     |     |            |     |

A. Problem Statement
The California Department of Public Health (CDPH) Center for Infectious Diseases (CID)
protects the people in California from the threat of preventable infectious diseases and assists
those living with an infectious disease in securing prompt and appropriate access to
healthcare, medications, and associated support services.
CDPH collects California constituents' public health data, including reportable lab results and
case reports from labs and healthcare providers across the United States in accordance with
State regulations. Most lab results are submitted electronically to CDPH through a Health Level
7 (HL7) Electronic Laboratory Reporting (ELR) version 2.5.1 message using a Simple Object
Access Protocol (SOAP) Application Programming Interface (API) gateway. The remaining lab
results are reported manually to CDPH or to the Local Health Jurisdiction (LHJ). Most manual
case reports are submitted via the California Reportable Disease Information Exchange
(CalREDIE) web-based interface, known as the Provider Portal, or faxed or emailed to Local
Health Departments (LHDs). In August 2022, CDPH began receiving Electronic Initial Case
Reports (eICR), another type of HL7 message, through CalREDIE for COVID-19 and
incorporated functionality to receive these electronic public health data via the Surveillance
and Public Health Information Reporting and Exchange (SaPHIRE) system in June 2023. In May
2024, CDPH initiated expansion of electronic case reporting (eCR) to include case reports of
syphilis, and subsequently mpox. CDPH plans to continue expansion of eCR to include
provider- reportable communicable diseases, and non-communicable diseases. Federal
requirements for health data, technology, and interoperability that healthcare providers
report to public health using Electronic Case Reporting (eCR) will increase the number of data
submitters and the reportable conditions for HL7 eICR messaging. The continued maintenance
and operations of SaPHIRE will allow for the system to support this expansion.
Data Systems Modernization
The cornerstone of public health surveillance and disease response is timely access to current,
complete, accurate, and reliable information, which begins with data collected by
laboratories, healthcare providers and LHDs. COVID-19 publicly exposed limitations in the
ability of CDPH to collect these data. Specifically, CDPH data systems were not able to
manage the high volume of data associated with COVID-19. In addition, there were
substantial quality problems with the data that were collected, including:
• Incomplete fields such as race and ethnicity.
• Duplicate reports from laboratories.
• Incorrect/incomplete information for accurate patient matching (name, address,
DOB, gender).
• Inconsistent use of codes and text labels for laboratory test and result values.
• System limitation to ingest and handle rapid surge in lab result submissions.
• Inadequate system performance monitoring architecture to maintain reliable,
continuous system availability.
CDPH did not have sufficient tools to enable holistic monitoring of system performance to
support pre-emptive action to avoid system down-time. Interoperable systems to support local
case investigation, patient and contact education, and contact tracing did not exist.
During the COVID-19 pandemic, extensive upgrades to CDPH data systems were
implemented and new systems were launched to manage large data volumes, facilitate data
flow, support case investigation, and contact tracing data, collect outbreak investigation
data, enable digital exposure notification, provide data automation, and provide advanced
analytic tools. Many of these systems interact with each other, creating a need for strategic
coordination, planning, and maintenance.
Maintenance and Operation (M&O) for the SaPHIRE system is crucial to support laboratory
and case reporting for over 80 reportable conditions, including influenza, tuberculosis,
measles, HIV, syphilis, and mpox. This enables California to have better quality, timelier, and
more complete surveillance for infectious diseases and facilitates more rapid and robust
1

response to current and future infectious disease outbreaks and emergencies. The SaPHIRE
system allows CDPH to receive reportable lab results and case reports that are the foundation
of CDPH’s communicable disease surveillance, outbreak investigation, and disease control
and response activities.
SaPHIRE System for Electronic Lab and Case Reporting
The California COVID Reporting System (CCRS) was implemented in October 2020 to address
the challenges of managing extremely high volumes of COVID-19 laboratory data that prior
systems could not successfully handle. It also provided upgraded capabilities for managing all
communicable disease laboratory data sent electronically. To maintain this system, CDPH in
partnership with CDT completed a new procurement in June 2022, resulting in a contract with
a new vendor. The contract term is a three-year M&O agreement (July 2022 through June
2025) with two 1-year optional extensions (July 2025 through June 2027). A transition between
the old and new vendor was completed by December 31, 2022. As part of the transition,
CCRS was renamed to the SaPHIRE system to recognize that the system receives public health
data for all reportable conditions, not just COVID-19. CDPH received $26.3 million in 2022-23
and $30.9 million in 2023-24, providing M&O support for two years. An additional $26.9 million
was approved for maintenance and operations in 2024-25 through the M&O for SaPHIRE BCP.
The IT positions received as part of the Disease Surveillance Readiness, Response, Recovery,
and Maintenance of IT Operations BCP provide oversight of program operations, support
contracts, cost management, and hold the vendor accountable to contract terms and
compliant with defined processes. IT and program staff participate in Scrum ceremonies and
collaborate with the vendor team to define and test complex user stories and requirements,
such as eCR. These approved General Fund allocations supplemented other federal and
state emergency funds as shown in the Resource History chart below.
With these improvements and progress towards data modernization, the great majority of
public health data are submitted electronically and managed by SaPHIRE rather than faxes or
manual data entry. More than 350 entities are connected directly to this system and
submitting results on behalf of thousands of entities. These entities include healthcare
providers, Health Care Organizations (HCOs) and laboratories that report their own public
health data, and aggregators or hubs that report on behalf of multiple providers and
laboratories. Incoming public health data are compared against existing results and reports to
identify, match, and remove duplicate records. Processed public health data are transferred
to CDPH’s Enterprise Rhapsody Gateway for routing to downstream public health systems,
including CalREDIE, Occupational Health Branch, Office of AIDS, Los Angeles, and San Diego
County disease surveillance systems. Data processed through SaPHIRE are used to monitor
reportable conditions, including infectious disease and testing trends. Additionally, SaPHIRE is
closely integrated with CalCONNECT as the information from positive lab results received in
SaPHIRE and processed through to CalREDIE for conditions such as COVID, mpox, tuberculosis,
syphilis, chlamydia, and gonorrhea can be transferred to CalCONNECT to enable LHJs to
initiate contact tracing and symptom monitoring activities.
2

Resource History - SaPHIRE

Program Budget  2019-20  2020-21  2021-22  2022-23  2023-24  2024-25
Authorized
|     | N/A  | $20,398  | $26,055  | $34,166  | $32,571  | $28,571  |
| --- | ---- | -------- | -------- | -------- | -------- | -------- |
Expenditures
Emergency
|     | N/A  | $20,398  | $26,055  | $0  | $0  | $0  |
| --- | ---- | -------- | -------- | --- | --- | --- |
Funds**
|     | N/A  | $0  | $0  | $27,424  | $32,571  | $28,571  |
| --- | ---- | --- | --- | -------- | -------- | -------- |
General Funds
| Federal Funds  | N/A  | $0  | $0  | $6,742  | $0  | $0  |
| -------------- | ---- | --- | --- | ------- | --- | --- |
Actual
|     | N/A  | $20,398  | $26,055  | $24,922  | $29,851  | NA  |
| --- | ---- | -------- | -------- | -------- | -------- | --- |
Expenditures
Emergency
|     | N/A  | $20,398  | $26,055  | $0  | $0  | N/A  |
| --- | ---- | -------- | -------- | --- | --- | ---- |
Funds**
| General Funds  | N/A  | $0   | $0   | $24,922  | $29,851  | N/A  |
| -------------- | ---- | ---- | ---- | -------- | -------- | ---- |
| Federal Funds  | N/A  | N/A  | $0   | $0       | $0       | N/A  |
| Revenues       | N/A  | N/A  | N/A  | N/A      | N/A      | N/A  |
|                |      | 0.0  | 0.0  | 6.0      | 6.0      | 6.0  |
Authorized
N/A
Positions
|                   |      | 0.0  | 0.0  | 3.0  | 5.0  | TBD*  |
| ----------------- | ---- | ---- | ---- | ---- | ---- | ----- |
| Filled Positions  | N/A  |      |      |      |      |       |
|                   |      | 0.0  | 0.0  | 3.0  | 1.0  | TBD*  |
| Vacancies         | N/A  |      |      |      |      |       |
* Projected expenditures are reported. Projected positions and vacancies are not yet final.
**Combination of General Funds and federal funds including funding from the Disaster Response-Emergency Operations Account (DREOA),
Epidemiology and Laboratory Capacity (ELC) grants, and limited term resources for mpox.
|     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- |
3

Workload History
Workload Measure PY - 4 PY - 3 PY - 2 PY-1 PY CY
Messages received
and successfully
7.35 million 67.9 million 99.7 million 38.6 million 15.7 million 18.6 million
processed (Lab
results)
Messages received
and successfully 0 0 0 219,108 1,036,903 1.6 million
processed (eICRs)
Submitters sending
public health data 564 4,939 5,536 1,663 1,780 850
(Lab)
Submitters sending
public health data 0 0 0 86 384 2300
(eCR)
Data Quality issues
0 355 650 349 1,131 1,200
resolved
B. Justification
Surveillance and Public Health Information Reporting and Exchange (SaPHIRE)
The SaPHIRE system supports CDPH’s need for a non-proprietary message gateway for the
frontline ingestion of public health data for all reportable disease conditions. The system
requires resources to ensure that it remains scalable to support additional data sources, data
volumes and data types to support the public health response to outbreaks, pandemics, and
other potential health threats. This became important with increasing data volumes from
COVID-19, and remains a priority for the increasing demands of newly reporting negative and
positive lab tests for other infectious diseases such as influenza and RSV, and threats of avian
influenza. Data processing requirements include data validation, normalization, and de-
duplication to ensure epidemiologists and public health professionals have access to
accurate, consistent, and high-quality data. Processed public health data must be
transmitted on a continuous flow to CDPH to be routed to downstream disease surveillance
systems. The SaPHIRE system also provides access to the raw public health data submitted
from labs and healthcare providers for validation and troubleshooting, tracks submitter
information, audits details of incoming data, and provides tracking metrics, including for
duplicate messages and processed messages.
Lastly, SaPHIRE requests support to continue critical functions to manage, notify and
immediately respond to system alerts and incidents – including system issues, data anomalies,
data processing disruptions, system outages or high-priority incidents.
M&O services for SaPHIRE include system operations, system monitoring, and ensuring
compliance with the latest security and privacy policies, including vulnerability monitoring,
intrusion detection, and firewall management. In addition, CDPH governance processes
provide opportunities to review, prioritize, and approve system improvement requests to meet
the evolving needs of CDPH and downstream systems pertaining to data collection, data
validation, and reporting and analytics capabilities. The CDPH governance review process
ensures changes to SaPHIRE align with the CDPH strategic vision, Future of Public Health (FoPH)
initiatives, CDPH architecture and security requirements, and comply with State M&O and PAL
requirements. Approved changes are managed within the product backlog and are
4

addressed during the Sprint planning meetings. The vendor supports user story development,
backlog grooming, Sprint planning, design, development, testing, training, and
implementation tasks.
CDPH plans to reduce long-term operational costs for the SaPHIRE solution by working with the
SaPHIRE M&O vendor in 2024-25 to transition the data uplift service from the current vendor to
a more cost-effective service to be provided by an alternate vendor. This transition is
expected to reduce service interruptions and increase security by eliminating the need to
send Public Health Information (PHI) to a third party. The new service utilizes an Application
Programming Interface (API) that only sends the clinical codes for evaluation. The transition is
scheduled to be completed by June 2025 resulting in an estimated annual savings of $3.8
million.
During 2025-26, CDPH plans to migrate the SaPHIRE system from the current vendor’s
environment to CDPH’s Azure environment. This will reduce annual operating costs and aligns
with the Future of Public Health’s recommendations by consolidating systems within CDPH’s
infrastructure and security domain. The transition effort includes standing up the new
infrastructure, migrating the application and all supporting architectural components and
services, completing integration testing, and establishing monitoring and support procedures.
In 2026-27, CDPH plans to have the vendor continue to support the SaPHIRE system for ELR and
eICR processing. As part of the negotiations for the optional year of services, CDPH will explore
options with the vendor in an effort to modify the terms of the contract to support the
infrastructure in collaboration with CDPH resources and reduce the operational support costs.
CDPH also plans to migrate support services to reduce reliance on the vendor and begin to
transition the workload for data quality and submitter management task support over to State
resources starting in 2025-26 and completed by 2026-27.
Partnering with a vendor for SaPHIRE, provides CDPH with greater ability to rapidly respond to
a surge and/or emergent public health concern and enables 24/7 system support. With an
existing relationship, knowledge of CDPH business and information technology standards and
practices, and an existing contract, CDPH is well-positioned for the next communicable
disease public health emergency.
Additionally, as CDPH continues to leverage SaPHIRE to receive eICRs for more disease
conditions, CDPH will expand our capacity to receive more complete race/ethnicity data on
provider-reportable diseases, increasing the Department’s capacity to identify and address
racial disparities. eICRs are reported from the health care provider’s Electronic Health Record
(EHR), where patient demographic data is collected more frequently and consistently than in
Laboratory Information Management Systems (LIMS), the primary source of ELR data. Based on
a preliminary study of three months of data, ethnicity completeness increased significantly to
approximately 90 percent or greater compared to initial ELR (approximately 40 percent
complete). The requested funding is categorized with additional details below:
SaPHIRE System Maintenance and Operations (M&O)
Of the $27.0 million requested in 2025-26, $2.9 million is for personnel costs and $24.1 million is
for technology service contracts, software licenses and interdepartmental services. Of the
$20.4 million requested in 2026-27, $2.9 million is for personnel costs and $17.5 million is for
technology service contracts, software licenses, and interdepartmental services.
Beginning 2027-28 and ongoing, $2.9 million is requested to support personnel costs and $13.4
million is requested for technology service contracts, software licenses and interdepartmental
services. These requests are essential for technology services, cloud hosting, software licenses,
and informatics to support M&O of SaPHIRE. Additional funding may be requested through a
future proposal for 2026-27 if a new vendor is selected during the procurement process.
SaPHIRE is a core element of the system that CDPH uses to collect public health data on all
reportable diseases. SaPHIRE enables CDPH to receive electronic data messages from
laboratories, health care organizations and other data submitters. This system is critical to
infectious disease prevention and control efforts, including for COVID-19, as well as
preparedness for future pandemic and emergency response. The funding requested will
provide the resources needed to support the M&O of SaPHIRE, and to provide the efficient
and consistent flow of electronic data to CDPH. In addition, these resources will support
5

integration and critical data exchange between SaPHIRE and other core CDPH systems
including CalREDIE and CalCONNECT.
SaPHIRE Data Quality and Submitter Support (DQSS) Team:
The Center for Infectious Diseases (CID) requests 7.0 permanent positions and $1.3 million in
2025-26 and ongoing to provide data quality and submitter management support through the
SaPHIRE Data Quality and Submitter Support (DQSS) Team. The SaPHIRE DQSS Team provides
ongoing support for the public health data submitters, management and resolution of Data
Quality issues and outreach. Examples of these duties include working directly with new data
submitters to onboard to the SaPHIRE systems, provisioning credentials, conducting user
acceptance testing and providing help and support in response to connectivity issues,
message processing or data quality issues. This work is currently being conducted by staff
supported by the SaPHIRE system vendor.
Research Data Manager 1.0
Research Data Specialist II 2.0
Research Data Specialist I 4.0
TOTAL 7.0
ITSD Data Quality Support Team:
Information Technology Services Division (ITSD) requests 3.0 permanent positions and
$591,000 in 2025-26 and ongoing to provide the technical expertise needed to transition the
Data Quality analysis from the current vendor and support the SaPHIRE Data Quality and
Submitter Support Team. These IT resources will follow agile Sprints to collaborate with the DQSS
Team and other stakeholders to enhance or develop new data quality reports and improve
processes. The IT resources will monitor and maintain the reports and dashboards, troubleshoot
issues, provide ad-hoc queries or extracts, and manage user roles and accounts.
Information Technology Specialist II 1.0
Information Technology Specialist I 2.0
TOTAL 3.0
A contract amendment is required to revise the Data Quality and Submitter Support services
and reduce the vendor’s costs beginning 2025-26. CDPH estimates that the vendor’s Data
Quality and Submitter Support costs will be reduced by 25 percent in 2025- 26 as CDPH hires
and trains the new program and ITSD staff described above. The vendor will provide
knowledge transfer and begin transitioning workload to CDPH resources by mid-year. CDPH
expects the transition to be completed by the end of 2025-26, eliminating the related vendor
costs in 2026-27.
ITSD Data Warehouse Support Team:
ITSD requests 2.0 permanent positions and $432,000 in 2025-26 and ongoing to provide the
technical expertise needed to transition the Data Warehouse support from IT contract
positions to CDPH staff. This team will be responsible for full M&O support of the data
transformation and load processes to ensure that SaPHIRE data is available to support CDPH
and LHD users. They will monitor data warehouse processes, troubleshoot issues, manage
accounts, and continuously improve performance. The team will collaborate with internal and
external stakeholders to modify data sources, standard queries, views, and roles, and integrate
additional datasets to support evolving reporting and analytics needs.
Information Technology Specialist II 2.0
TOTAL 2.0
ITSD Reportable Conditions and Immunization (RCI) Board Operations:
6

ITSD requests 2.0 permanent positions and $403,000 in 2025-26 and ongoing to operate,
manage, and mature the governance processes for the RCI Board. These positions will assist
CDPH in maturing the model for ITSD and CID stakeholders to prioritize efforts and efficiently
manage IT capacity and services to achieve both business and IT strategic objectives. This
governance board works in parallel with project management and service delivery teams to
manage efforts, resources, and timelines in accordance. The RCI Board provides leadership
alignment, clear accountability, and transparency. These positions will work closely with the
RCI Board members and other stakeholders to define governance frameworks, standards,
tools, processes, and templates, as well as preparing for and facilitating stakeholder
governance meetings.
Information Technology Specialist I 1.0
Information Technology Specialist II 1.0
TOTAL 2.0
CDPH Administration Division:
The Administration Division within CDPH requests 1.0 permanent position in 2025-26 to support
general administrative functions including activities such as budget building, human resources,
contracting, purchasing, and conducting all other analytical and administrative support
needs.
Associate Governmental Program Analyst 1.0
TOTAL 1.0
C. Departmentwide and Statewide Considerations
This proposal aligns with several state priorities:
1. California Health and Human Services Agency guiding principles to advance data-
driven and person-centered services statewide to advance a California for All by
driving action to address the health needs of our most vulnerable communities and
populations. SaPHIRE enables CDPH, through eCR, to efficiently collect demographic
data, such as race and ethnicity, in an automated standardized manner directly from
electronic health records (EHRs), without the need for manual investigator follow-up.
2. CDPH 2019-2022 Public Health Strategic Map: CDPH’s Strategic Map sets forth the
department’s Mission, Vision, and Strategic direction. This proposal is consistent with the
following objectives in the 2019 to 2022 Public Health Strategic Map:
• Protect the public’s health by strengthening the foundational public health and
health care infrastructure at the state and local levels to enhance California’s
resilience to current and emerging health threats, respond effectively to health
threats and emergencies, and upgrade capacity and capability of laboratory
testing.
• Promote health and wellness to prevent disease and injury and foster vibrant,
resilient, and prosperous communities by implementing innovative prevention
strategies, improving statewide health outcomes by advancing protective
measures and reducing risk and elevating public awareness of key health
messages.
3. The department’s Future of Public Health (FoPH) initiative, which calls for CDPH to
leverage the power of the Cloud for our computing needs. SaPHIRE closely aligns with
FoPH Initiative 1 (Cloud Infrastructure) as SaPHIRE is built and hosted on a scalable and
secure cloud architecture. In addition, CDPH plans to move the SaPHIRE system into
CDPH’s Azure environment providing centralized support and increased security.
4. Governor Gavin Newsom’s policies to envision a healthy California for All and promote
healthy lifestyles for individuals and families; reducing or eliminating health disparities
while promoting health equity, including for vaccine preventable diseases; being ready
7

for future emerging infectious diseases; and harnessing data systems to accomplish
these goals.
D. Outcomes and Accountability
Since the beginning of the COVID-19 pandemic, CDPH has provided situational awareness
requiring several epidemiologic and surveillance functions for local, state, and federal public
health partners, as well as CDPH and California Health and Human Services leadership, with
the overall outcome of reduced morbidity and mortality from COVID-19 and reduced health
inequities in Californians. This request will enable CDPH to support data and technology
platforms for improved data collection, integration, and data sharing with LHDs, streamlined
public communication, and enhanced disease investigation for all reportable conditions. The
data collected will enable analyses of health disparities and will be used to guide response
activities and new policies to reduce morbidity and mortality, as well as social and economic
disruption. SaPHIRE is critical to manage the ongoing impacts of infectious diseases and
respond to future threats to sustain gains made during the pandemic. This funding will
maintain the licensing and staffing of the platforms on which this system operates, and the
data connections and external licensing needed to move data between these platforms.
CDPH tracks key metrics of performance for the SaPHIRE system, including the number of
messages received and processed, data quality issues resolved, and the number of submitters
sending public health data.
Projected Outcomes
Workload Measure 2024-25 2025-26 2026-27 2027-28 2028-29 2029-30
Messages received and
successfully processed 18.6 million 19 million 19 million 19 million 19 million 19 million
(Lab results)
Messages received and
successfully processed 1.6 million 1.8 million 3.6 million 4 million 4.4 million 4.8 million
(eICRs)
Submitters sending public
850 850 850 850 850 850
health data (Lab)
Submitters sending public
2,300 2,600 5,200 5,700 6,300 6,900
health data (eCR)
Data quality issues
1,200 1,200 1,200 1,200 1,200 1,200
resolved
8

E. Implementation Plan
System Operations and Contract Management
Timeline Activity
July 2025-26 and Ongoing Maintain operations at current levels.
July 2025 – June 2026 Transition SaPHIRE system from AWS to CDPH’s Azure
infrastructure.
• Partner with the SaPHIRE M&O vendor to
transition SaPHIRE from AWS to CDPH’s
Azure environment.
• Includes standing up the new infrastructure,
migrating the application and all supporting
architectural components and services,
integration testing, and establishing monitoring
and support procedures.
Sept 2025 – June 2026 Amend current SaPHIRE M&O vendor contract
for optional year 5.
• Re-negotiate costs and amend M&O contract to
exercise optional contract year 5.
• Modify contract terms and cost for the
vendor to support the infrastructure in
collaboration with CDPH resources.
January 2026 – December 2026 Conduct Procurement for new M&O Support
contract with planned start in January 2027, to
allow time for knowledge transfer and transition
activities for a potential new vendor.
Recruitment and Staffing
Timeline Activity
July 2025 – September 2025 Fill first group of positions to support initial transition
activities from SaPHIRE vendor resources to State
resources:
• Advertise, recruit, and hire for RDM (1), RDS II
(1), RDS I (1), AGPA (1), ITS I (3) and ITS II (4)
positions.
September 2025 – December 2025 Conduct onboarding, training, and begin
transition of support from vendor to State
resources.
December 2025 – February 2026 Fill remaining positions to complete transition from
current vendor-supported activities to State
resources:
• Advertise, recruit, and hire for RDS II (1) and RDS
I (3),
March – June 2026 Conduct onboarding, training, and complete
transition of support from vendor to State resources.
9

F. Supplemental Information
Attachment A: BCP Fiscal Detail Sheet
Attachment B: Workload Analysis
Attachment C: Current Organizational Charts
Attachment D: Proposed Organizational Charts
10

BCP Fiscal Detail Sheet
BCP Title: Maintenance and Operations Support for the Surveillance and Public Health Information Reporting and Exchange (SaPHIRE)
System
BR Name: 4265-155-BCP-2025-GB
Budget Request Summary (dollars in thousands)
Personal Services
| Personal Services      | FY25     |      | FY25    |        | FY25  |        | FY25  |        | FY25  |        | FY25  |        |
| ---------------------- | -------- | ---- | ------- | ------ | ----- | ------ | ----- | ------ | ----- | ------ | ----- | ------ |
|                        | Current  |      | Budget  |        | BY+1  |        | BY+2  |        | BY+3  |        | BY+4  |        |
|                        | Year     |      | Year    |        |       |        |       |        |       |        |       |        |
| Positions - Permanent  |          | 0.0  |         | 15.0   |       | 15.0   |       | 15.0   |       | 15.0   |       | 15.0   |
| Total Positions        |          | 0.0  |         | 15.0   |       | 15.0   |       | 15.0   |       | 15.0   |       | 15.0   |
|                        |          | 0    |         | 1,513  |       | 1,513  |       | 1,513  |       | 1,513  |       |        |
| Salaries and Wages     |          |      |         |        |       |        |       |        |       |        |       | 1,513  |
Earnings - Permanent
Total Salaries and Wages  $0  $1,513  $1,513  $1,513  $1,513  $1,513
| Total Staff Benefits  |     | 0   |     | 897  |     | 897  |     | 897  |     | 897  |     | 897  |
| --------------------- | --- | --- | --- | ---- | --- | ---- | --- | ---- | --- | ---- | --- | ---- |
Total Personal Services  $0  $2,410  $2,410  $2,410  $2,410  $2,410
Operating Expenses and Equipment
Operating Expenses and Equipment  FY25  FY25  FY25  FY25  FY25  FY25
|                          | Current  |     | Budget  |      | BY+1  |      | BY+2  |      | BY+3  |      | BY+4  |      |
| ------------------------ | -------- | --- | ------- | ---- | ----- | ---- | ----- | ---- | ----- | ---- | ----- | ---- |
|                          | Year     |     | Year    |      |       |      |       |      |       |      |       |      |
| 5301 - General Expense   |          | 0   |         | 687  |       | 657  |       | 620  |       | 620  |       | 620  |
| 5302 - Printing          |          | 0   |         | 30   |       | 30   |       | 30   |       | 30   |       | 30   |
| 5320 - Travel: In-State  |          | 0   |         | 120  |       | 120  |       | 120  |       | 120  |       | 120  |
| 5322 - Training          |          | 0   |         | 15   |       | 15   |       | 15   |       | 15   |       | 15   |
5340 - Consulting and Professional Services -
|     |     | 0   |     | 1,988  |     | 2,120  |     | 1,814  |     | 1,814  |     | 1,814  |
| --- | --- | --- | --- | ------ | --- | ------ | --- | ------ | --- | ------ | --- | ------ |
Interdepartmental
5340 - Consulting and Professional Services - External  0  21,319  14,554  10,775  10,775  10,775
| 5342 - Departmental Services  |     | 0   |     | 210  |     | 210  |     | 210  |     | 210  |     | 210  |
| ----------------------------- | --- | --- | --- | ---- | --- | ---- | --- | ---- | --- | ---- | --- | ---- |
5368 - Non-Capital Asset Purchases - Equipment  0  221  284  306  306  306
Total Operating Expenses and Equipment  $0  $24,590  $17,990  $13,890  $13,890  $13,890
11

Total Budget Request
| Total Budget Request  | FY25     | FY25    | FY25  | FY25  | FY25  | FY25  |
| --------------------- | -------- | ------- | ----- | ----- | ----- | ----- |
|                       | Current  | Budget  | BY+1  | BY+2  | BY+3  | BY+4  |
|                       | Year     | Year    |       |       |       |       |
Total Budget Request  $0  $27,000  $20,400  $16,300  $16,300  $16,300
Fund Summary
Fund Source
| Fund Source  | FY25     | FY25    | FY25  | FY25  | FY25  | FY25  |
| ------------ | -------- | ------- | ----- | ----- | ----- | ----- |
|              | Current  | Budget  | BY+1  | BY+2  | BY+3  | BY+4  |

|     | Year  | Year  |     |     |     |     |
| --- | ----- | ----- | --- | --- | --- | --- |
State Operations - 0001 - General Fund  0  27,000  20,400  16,300  16,300  16,300
Total State Operations Expenditures  $0  $27,000  $20,400  $16,300  $16,300  $16,300
Total All Funds  $0  $27,000  $20,400  $16,300  $16,300  $16,300
Program Summary
Program Funding
| Program Funding  | FY25     | FY25    | FY25  | FY25  | FY25  | FY25  |
| ---------------- | -------- | ------- | ----- | ----- | ----- | ----- |
|                  | Current  | Budget  | BY+1  | BY+2  | BY+3  | BY+4  |
|                  | Year     | Year    |       |       |       |       |
4045023 - Infectious Diseases  0  27,000  20,400  16,300  16,300  16,300
Total All Programs  $0  $27,000  $20,400  $16,300  $16,300  $16,300

12

Personal Services Details
Positions
| Positions  | FY25     | FY25    | FY25  | FY25  | FY25  | FY25  |
| ---------- | -------- | ------- | ----- | ----- | ----- | ----- |
|            | Current  | Budget  | BY+1  | BY+2  | BY+3  | BY+4  |
|            | Year     | Year    |       |       |       |       |
VR00 -  Various (Eff. 07-01-2025)  0.0  15.0  15.0  15.0  15.0  15.0
| Total Positions  | 0.0  | 15.0  | 15.0  | 15.0  | 15.0  | 15.0  |
| ---------------- | ---- | ----- | ----- | ----- | ----- | ----- |
Salaries and Wages
| Salaries and Wages  | FY25     | FY25    | FY25  | FY25  | FY25  | FY25  |
| ------------------- | -------- | ------- | ----- | ----- | ----- | ----- |
|                     | Current  | Budget  | BY+1  | BY+2  | BY+3  | BY+4  |
|                     | Year     | Year    |       |       |       |       |
VR00 -  Various (Eff. 07-01-2025)  0  1,513  1,513  1,513  1,513  1,513
Total Salaries and Wages  $0  $1,513  $1,513  $1,513  $1,513  $1,513

Staff Benefits
| Staff Benefits  | FY25     | FY25    | FY25  | FY25  | FY25  | FY25  |
| --------------- | -------- | ------- | ----- | ----- | ----- | ----- |
|                 | Current  | Budget  | BY+1  | BY+2  | BY+3  | BY+4  |
|                 | Year     | Year    |       |       |       |       |
5150900 - Staff Benefits - Other  0  897  897  897  897  897
| Total Staff Benefits  | $0  | $897  | $897  | $897  | $897  | $897  |
| --------------------- | --- | ----- | ----- | ----- | ----- | ----- |
Total Personal Services
| Total Personal Services  | FY25     | FY25    | FY25  | FY25  | FY25  | FY25  |
| ------------------------ | -------- | ------- | ----- | ----- | ----- | ----- |
|                          | Current  | Budget  | BY+1  | BY+2  | BY+3  | BY+4  |
|                          | Year     | Year    |       |       |       |       |
Total Personal Services  $0  $2,410  $2,410  $2,410  $2,410  $2,410

13

Attachment B
Workload Analysis
Center for Infectious Diseases
PRIME Branch
CalREDIE Surveillance Section/SaPHIRE
Data Quality and Submitter Support
(DQSS) Team
Research Data Manager
1.0 Position
Hours Total
Number of
Activity per Annual
Items
Item Hours
Provides leadership and guidance to the Lab Reporting Unit. 10 72 720
Responsible for supervising, managing and motivating Lab
Reporting Unit team members on a daily basis. Supervises the
work efforts of data team analysts to review incoming lab reports,
data extracts, dashboards, and portals to identify reporting
exceptions. Monitors and informs SaPHIRE data analysts of their
progress and performance through feedback and formal
performance evaluation.
Provides direct oversight on existing operations and develops 15 36 540
novel or ad hoc processes and protocols for analysis,
investigation, resolution, and reporting of exceptions in response
to CDPH needs. Oversees and supervises the identification of
new data submitters and supervises team responsible to
coordinate onboarding for lab data reporting. Oversees and
coordinates the process of manual adjudication of records that
are received with incomplete information to ensure availability to
local public health partners in a timely manner. Documents and
communicates identified issues succinctly and in a timely fashion,
escalating issues to Center and Division leadership affecting test
and/or case counts.
Establishes and maintains reliable, efficient, and effective 6 75 450
methods for communicating with involved partners. Assists with
the generation of data visualizations and written and oral reports.
Coordinates with CDPH programs in the Division of
Communicable Disease Control (DCDC) and Infectious Disease
Laboratory Branch (IDLB) to ensure reliable, consistent,
complete and timely transmission of reportable disease data from
laboratories.
Performs other duties as directed by the CalREDIE Surveillance 1 90 90
Program Chief.
Total hours for workload projected for this classification 1,800
1,800 hours = 1 Position
Actual number of Positions requested 1.0
14

Attachment B
Workload Analysis
Center for Infectious Diseases
PRIME Branch
CalREDIE Surveillance Section/SaPHIRE
Data Quality and Submitter Support
(DQSS) Team
Research Data Specialist II
2.0 Position
Hours Total
Number of
Activity per Annual
Items
Item Hours
Leads and assists the coordination of the work efforts of reporting
analysts to review incoming lab reports, data extracts,
dashboards, and portals to identify reporting exceptions.
Develops standard processes and protocols for analysis, 10 144 1440
investigation, resolution, and reporting of exceptions. Oversees
and coordinates the identification of new data submitters and
coordinates onboarding for lab reporting.
Leads the Quality Assurance/Quality Control (QA/QC) processes
on data received electronically. Oversees and coordinates the
process of manual adjudication of records that are received with 2 540 1080
incomplete information to ensure availability to local public health
partners in a timely manner.
Documents and communicates identified issues succinctly and in
a timely fashion, escalating to management issues affecting test
and/or case counts. Establish and maintains reliable, efficient, 5 180 900
and effective methods for communicating with involved partners.
Creates data visualizations and written and oral reports
Performs other duties as directed by the Unit Chief. 1 180 180
Total hours for workload projected for this classification 3,600
1,800 hours = 1 Position
Actual number of Positions requested 2.0
15

Attachment B
Workload Analysis

Center for Infectious Diseases
PRIME Branch
CalREDIE Surveillance Section/SaPHIRE
Data Quality and Submitter Support
(DQSS) Team
Research Data Specialist I
4.0 Position

|     |     | Hours  | Total  |
| --- | --- | ------ | ------ |
Number of
| Activity  |     | per  | Annual  |
| --------- | --- | ---- | ------- |
Items
|     |     | Item  | Hours  |
| --- | --- | ----- | ------ |
Independently analyze incoming report data, extracts of reporting
data, and Tableau dashboard to conduct quality assurance and
identify reporting exceptions (e.g., issues with lab report
message content or structure, transmission anomalies, etc.).
|     |     |     |     |
| --- | --- | --- | --- |
Conduct data analyses to identify laboratories not reporting or not  8  360  2880
reporting in compliance with standards (e.g., LOINC codes,
SNOMED codes, inclusion of demographic information), and
collaborate with laboratories and Lab Field Services (LFS) to
achieve compliance.
Evaluate new lab data submitters and coordinate onboarding for
reporting. Produce data visualizations and written and oral
reports. Communicate with laboratories to ensure compliance
with data transmission standards and compliance with CDPH
|     |     |     |     |
| --- | --- | --- | --- |
standard file formats. Conduct Quality Assurance/Quality Control
|     | 8   | 270  | 2160  |
| --- | --- | ---- | ----- |
(QA/QC) on data received via Manual Laboratory Reporting
Module (MLRM), comma separated values (.CSV) files, and
electronic laboratory reports (ELR) to ensure data submitted by
laboratories are complete, correct and compliant with CDPH lab
data reporting requirements.
Document and communicate identified issues succinctly and in a
timely fashion, escalating issues affecting test and/or case
|     |     |     |     |
| --- | --- | --- | --- |
counts. Establish and maintain reliable, efficient, and effective
|     | 4   | 360  | 1440  |
| --- | --- | ---- | ----- |
methods for communicating with involved partners. Work in
collaboration with other Data Team Analysts and support other
reporting projects, as needed.
Perform other duties as directed by the CalREDIE Lab Reporting
|     | 1   | 720  | 720  |
| --- | --- | ---- | ---- |
Unit Chief
Total hours for workload projected for this classification      7,200
| 1,800 hours = 1 Position              |     |     |      |
| ------------------------------------- | --- | --- | ---- |
| Actual number of Positions requested  |     |     | 4.0  |
16

Attachment B
Workload Analysis

Information Technology Services Division (ITSD)
Application Technology Support Branch (ATSB)
Disease Technology Management Section (DTMS)
Information Technology Specialist I
2.0 Positions

|     |            |        | Total  |
| --- | ---------- | ------ | ------ |
|     | Number of  | Hours  |        |
Activity  Annual
|     | Items  | per Item  |     |
| --- | ------ | --------- | --- |
Hours
| Collaborate with SaPHIRE program team and other  |     |     |     |
| ------------------------------------------------ | --- | --- | --- |
stakeholders to enhance or develop additional Data Quality
reports and processes. Participate in two-week sprints to  24  80  1920
define, develop, test and deploy new or revised reports and
dashboards.
Monitor processes and troubleshoot issues. Document
|     | 52  | 10  | 520  |
| --- | --- | --- | ---- |
processes.
Provide end-user support and develop ad-hoc data queries
|     | 52  | 10  | 520  |
| --- | --- | --- | ---- |
and extracts, as needed.
| Manage user roles and accounts.  | 52  | 2   | 104  |
| -------------------------------- | --- | --- | ---- |
Participate in SaPHIRE agile ceremonies during the two-
week sprints to be familiar with system modifications that  24  14  336
may impact Data Quality reporting requirements.
Participate in weekly collaborative, multi-disciplinary and
technical meetings. Provide status updates and identify  50  4  200
risks.
| Total hours for workload projected for this  |     |     | 3,600  |
| -------------------------------------------- | --- | --- | ------ |
classification
| 1,800 hours = 1 Position              |     |     |      |
| ------------------------------------- | --- | --- | ---- |
| Actual number of Positions requested  |     |     | 2.0  |
17

Attachment B
Workload Analysis

Information Technology Services Division (ITSD)
Application Technology Support Branch (ATSB)
Disease Technology Management Section (DTMS)
Information Technology Specialist II
1.0 Positions

|     |            |        | Total  |
| --- | ---------- | ------ | ------ |
|     | Number of  | Hours  |        |
Activity  Annual
|     | Items  | per Item  |     |
| --- | ------ | --------- | --- |
Hours
| Collaborate with SaPHIRE program team and other  |     |     |     |
| ------------------------------------------------ | --- | --- | --- |
stakeholders to enhance or develop additional Data Quality
reports and processes. Lead two-week sprints to define,  24  40  960
develop, test and deploy new or revised reports and
dashboards.
| Monitor processes and troubleshoot issues.  | 52  | 2   | 104  |
| ------------------------------------------- | --- | --- | ---- |
Lead the report and dashboard development efforts.
|     |     |     |     |
| --- | --- | --- | --- |
Manage tasks, clear roadblocks, and escalate issues.
|     | 52  | 8   | 416  |
| --- | --- | --- | ---- |
Establish standard tools and practices, and document
processes.
Participate in weekly collaborative, multi-disciplinary and
technical meetings. Provide status updates and identify  50  4  200
risks.
Evaluate new tools and processes to improve efficiencies
and apply best practices. Identify and propose technical
|                                                     |     |     |     |
| --------------------------------------------------- | --- | --- | --- |
| alternatives to solve customer requests and system  |     |     |     |
problems. Work in consultation with ITSD stakeholders,  24  5  120
including the Information Security Office, Security
Operations Center, Enterprise Architecture and Enterprise
Support Services.
| Total hours for workload projected for this  |     |     | 1,800  |
| -------------------------------------------- | --- | --- | ------ |
classification
| 1,800 hours = 1 Position              |     |     |      |
| ------------------------------------- | --- | --- | ---- |
| Actual number of Positions requested  |     |     | 1.0  |
18

Attachment B
Workload Analysis

Information Technology Services Division (ITSD)
Application Technology Support Branch (ATSB)
Disease Technology Management Section (DTMS)
Information Technology Specialist II
2.0 Positions

|     |            |        | Total  |
| --- | ---------- | ------ | ------ |
|     | Number of  | Hours  |        |
Activity  Annual
|     | Items  | per Item  |     |
| --- | ------ | --------- | --- |
Hours
Maintain data transformation and load processes to ensure
|     |     |     |     |
| --- | --- | --- | --- |
that the data warehouse is available to support CDPH and
|     | 52  | 10  | 520  |
| --- | --- | --- | ---- |
LHJ users. Establish standard tools and practices, and
document processes. Monitor and trouble shoot issues.
Manage tasks, clear roadblocks, and escalate issues.  52  5  260
Collaborate with internal and external business partners,
including LHJ users to understand reporting and analytics
needs, goals, performance, and functional expectations.
|     |     |     |     |
| --- | --- | --- | --- |
Define user stories to modify data sources, standard  24  80  1920
queries, views, or roles; or integrate additional datasets.
Lead two-week sprints to define, develop, test and deploy
data warehouse changes.
Participate in weekly collaborative, multi-disciplinary and
technical meetings. Provide status updates and identify  50  8  400
risks.
Evaluate new tools and processes to improve efficiencies
and apply best practices. Identify and propose technical
| alternatives to solve customer requests and system  |     |     |     |
| --------------------------------------------------- | --- | --- | --- |
problems. Work in consultation with ITSD stakeholders,  25  20  500
including the Information Security Office, Security
Operations Center, Enterprise Architecture and Enterprise
Support Services.
| Total hours for workload projected for this  |     |     | 3,600  |
| -------------------------------------------- | --- | --- | ------ |
classification
| 1,800 hours = 1 Position              |     |     |      |
| ------------------------------------- | --- | --- | ---- |
| Actual number of Positions requested  |     |     | 2.0  |
19

Attachment B
Workload Analysis

Information Technology Services Division (ITSD)
Application Technology Support Branch (ATSB)
Disease Technology Management Section (DTMS)
Information Technology Specialist I
1.0 Positions

|     |            |        | Total  |
| --- | ---------- | ------ | ------ |
|     | Number of  | Hours  |        |
Activity  Annual
|     | Items  | per Item  |     |
| --- | ------ | --------- | --- |
Hours
Collaborate with ITSD and CID stakeholders for the ITSD
|     |     |     |     |
| --- | --- | --- | --- |
Reportable Conditions and Immunization (RCI) Board
|     | 52  | 6   | 312  |
| --- | --- | --- | ---- |
Operations. Assist with the development and
implementation of governance processes to achieve
efficient management of IT capacity
and services to achieve both business and IT objectives.
| Coordinate with ITSD and CID stakeholders to prepare  |     |     |     |
| ----------------------------------------------------- | --- | --- | --- |
materials for weekly, monthly and quarterly meetings.  52  10  520
Maintain associated meeting materials and work products.
| Update tools, templates and documentation, and  |     |     |     |
| ----------------------------------------------- | --- | --- | --- |
communicate changes to stakeholders. Provide overviews  52  10  520
and operational support to new stakeholders.
Assist with development of impact assessments, findings,
recommendations, and other work products. Facilitate  24  10  240
quality assurance reviews.
Participate in weekly collaborative, multi-disciplinary and
technical meetings. Provide status updates and identify  52  4  208
issues and risks.
| Total hours for workload projected for this  |     |     | 1,800  |
| -------------------------------------------- | --- | --- | ------ |
classification
| 1,800 hours = 1 Position              |     |     |      |
| ------------------------------------- | --- | --- | ---- |
| Actual number of Positions requested  |     |     | 1.0  |
20

Attachment B
Workload Analysis

Information Technology Services Division (ITSD)
Application Technology Support Branch (ATSB)
Disease Technology Management Section (DTMS)
Information Technology Specialist II
1.0 Positions

|     |            |        | Total  |
| --- | ---------- | ------ | ------ |
|     | Number of  | Hours  |        |
Activity  Annual
|     | Items  | per Item  |     |
| --- | ------ | --------- | --- |
Hours
Collaborate with ITSD and CID stakeholders for the ITSD
Reportable Conditions and Immunization (RCI) Board
Operations. Lead the development and implementation of
governance processes to achieve efficient management of  52  6  312
IT capacity and services to achieve both business and IT
objectives. Facilitate stakeholder sessions to define,
develop, implement and maintain governance strategies,
frameworks, templates and
processes.
Make recommendations for continued maturity to promote
|     |     |     |     |
| --- | --- | --- | --- |
accountability and transparency. Facilitate working sessions
|     | 52  | 10  | 520  |
| --- | --- | --- | ---- |
pertaining to process improvements and implementation of
new tools and processes.
Update tools, templates and documentation, and
|     | 52  | 10  | 520  |
| --- | --- | --- | ---- |
communicate changes to stakeholders. Provide overviews
and operational support to new stakeholders.
| Coordinate the development and maintenance of the  |     |     |     |
| -------------------------------------------------- | --- | --- | --- |
IT/Business Governance Framework and Operational
|     |     |     |     |
| --- | --- | --- | --- |
Workplans. Ensure alignment with departmental standards
|     | 24  | 10  | 240  |
| --- | --- | --- | ---- |
and processes. Facilitate communication with ePMO,
Enterprise Architecture, Information Security Office and
Enterprise Support Services.
Participate in weekly collaborative, multi-disciplinary and
technical meetings. Provide status updates and manage  52  4  208
risks and issues.
| Total hours for workload projected for this  |     |     | 1,800  |
| -------------------------------------------- | --- | --- | ------ |
classification
| 1,800 hours = 1 Position              |     |     |      |
| ------------------------------------- | --- | --- | ---- |
| Actual number of Positions requested  |     |     | 1.0  |
21

Attachment B
Workload Analysis

California Department of Public Health
Administration
Associate Governmental Program Analyst
1.0 Position

Total
|     | Number  | Hours  |     |
| --- | ------- | ------ | --- |
Activity  Annual
|     | of Items  | per Item  |     |
| --- | --------- | --------- | --- |
Hours
Prepares, reviews, and proofreads a variety of written
documents, including correspondence, contracts, service
orders, procurement documents, reports, manuscripts, and
|     |     |     |     |
| --- | --- | --- | --- |
briefs. Prepares the budget galley, supplemental schedules,
|     | 24  | 25  | 600  |
| --- | --- | --- | ---- |
and Department of Finance (DOF) reports for management
review. Reviews, analyzes, and reconciles the budget system to
he DOF budget figures.
Monitors appropriation and revenue balances monthly. Reviews
|     |     |     |     |
| --- | --- | --- | --- |
FI$Cal reports and performs monthly appropriation
|     | 14  | 30  | 420  |
| --- | --- | --- | ---- |
reconciliation. Maintains a Cash Spreadsheet for tracking of
revenue received.
Works closely with Accounting and Budget Section managers,
supervisors and professional staff, and provides advice and
|     |     |     |     |
| --- | --- | --- | --- |
technical assistance on expenditure and/or revenue
|     | 23  | 10  | 230  |
| --- | --- | --- | ---- |
transactions. Provides a recommendation or plan of action to
correct erroneous postings.
Independently studies and analyzes draft, and finalizes new,
| renewal, and amendment contract and grant agreement  |     |     |     |
| ---------------------------------------------------- | --- | --- | --- |
| packages and develops timely findings and written    |     |     |     |
recommendations for altering and improving those packages
|     |     |     |     |
| --- | --- | --- | --- |
to secure departmental and control agency approval.
Agreement package requests may include various contract  10  40  400
forms, law and policy citation exhibits, contractor instructional
attachments, award/selection documentation, control agency
policy exception requests, and other materials needed for
determining legal sufficiency and policy compliance.
| Extracts and/or evaluates data from the Management  |     |     |     |
| --------------------------------------------------- | --- | --- | --- |
Information Retrieval System Database to generate a variety of
|     |     |     |     |
| --- | --- | --- | --- |
comprehensive accurate personnel reports to be provided to
|     | 10  | 15  | 150  |
| --- | --- | --- | ---- |
management. Provides guidance and assistance to supervisors
and managers relative to varied personnel policies, standards,
rules, and procedures.
Total hours for workload projected for this classification      1,800
| 1,800 hours = 1 Position              |     |     |      |
| ------------------------------------- | --- | --- | ---- |
| Actual number of Positions requested  |     |     | 1.0  |
22

24

25

26
