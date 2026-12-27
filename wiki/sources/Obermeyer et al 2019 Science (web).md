---
title: Obermeyer et al 2019 Science (web)
type: source
created: 2026-12-26
updated: 2026-12-26
source_count: 1
tags: [C, D, algorithmic-bias, health, risk-prediction, label-choice, peer-reviewed, uc-berkeley, science]
elements: [C, D]
origin: web
tier: peer-reviewed
citable: yes
url: https://escholarship.org/content/qt6h92v832/qt6h92v832.pdf
rehost: no
---

# Obermeyer et al 2019 Science (web)

## Citation

Obermeyer, Z., Powers, B., Vogeli, C., and Mullainathan, S. "Dissecting racial bias in an algorithm used to manage the health of populations." *Science* 366(6464): 447–453, 2019-10-25. DOI: [10.1126/science.aax2342](https://doi.org/10.1126/science.aax2342). Copy in UC Berkeley Previously Published Works, eScholarship, University of California: https://escholarship.org/uc/item/6h92v832.

https://escholarship.org/content/qt6h92v832/qt6h92v832.pdf. The consortium's wiki fetched it 2026-12-26. Read 2026-12-26. The library does not rehost this source: the copy is not in `raw/`. The record lists it as peer reviewed.

## Bottom line

- The article studies one commercial algorithm that health systems use to pick patients for "high-risk care management" programs.
- At a given risk score, Black patients are sicker than White patients. The authors report that fixing this gap would raise the share of Black patients in the program from 17.7 to 46.5 percent.
- The bias comes from the label. The algorithm predicts health care cost, not illness, and less money goes to the care of Black patients.
- The authors train three new predictors on other labels. In their Table 2, a label of active chronic conditions gives a Black share of 26.7 percent in the highest-risk group. A label of total costs gives 14.1 percent.

## Background

Ziad Obermeyer and Sendhil Mullainathan are among the four authors, from UC Berkeley, Brigham and Women's Hospital, Massachusetts General Hospital and the University of Chicago. The paper is in the Economics section of *Science*. The authors had access to the algorithm's inputs, outputs and objective function. They worked with a large academic hospital. Another page in the library holds the Europe PMC record of the same paper ([Obermeyer et al 2019 Science Europe PMC record (web)](Obermeyer%20et%20al%202019%20Science%20Europe%20PMC%20record%20%28web%29.md)).

## Key claims

- "At a given risk score, Black patients are considerably sicker than White patients, as evidenced by signs of uncontrolled illnesses." (Abstract)
- "Remedying this disparity would increase the percentage of Black patients receiving additional help from 17.7 to 46.5%." (Abstract)
- "The bias arises because the algorithm predicts health care costs rather than illness, but unequal access to care means that we spend less money caring for Black patients than for White patients." (Abstract)
- "Thus, the algorithm’s prediction on health needs is, in fact, a prediction on health costs." (Mechanism of bias)
- "accurate prediction of costs necessarily means being racially biased on health." (Mechanism of bias)
- "Our findings highlight the importance of the choice of the label on which the algorithm is trained." (Problem formulation)
- "Blacks have 26.3% more chronic illnesses than Whites (4.8 versus 3.8 distinct conditions; P < 0.001)." (Health disparities conditional on risk score)

## Evidence and method

The study uses data from one large academic hospital. The sample has 6079 Black patients and 43,539 White patients enrolled in risk-based contracts from 2013 to 2015. Race comes from patient self-report in hospital records. The authors compare the algorithm's risk score with realized health, measured by chronic conditions and biomarkers, and with realized cost. They run a simulation that replaces healthier White patients above a threshold with sicker Black patients below it. They also train three new predictors on other labels: total cost, avoidable cost and health.

## Limits

- The article studies one algorithm in one health system. The authors say that it is typical of an industry approach, and that the mechanism likely operates elsewhere.
- The article deals with a health care risk score. It does not cover compute, cloud platforms or public sector infrastructure.
- The copy is a text layer from the PDF. The two printed columns can alternate, so a sentence can run into text from the other column. Tables 1 to 3 and the figures lose their layout. The PDF is the authority.
