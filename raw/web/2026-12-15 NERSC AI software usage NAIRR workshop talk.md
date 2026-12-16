---
url: https://events.cels.anl.gov/event/529/attachments/653/2279/Bhimji_ML%40NERSC%202024%20survey%20-%20NAIRR%20Workshop.pdf
fetched: 2026-12-15
publisher: "NERSC AI Services Team"
published: 2024-12-03
original: 2026-12-15 NERSC AI software usage NAIRR workshop talk.pdf
rehost: yes
---

_Markdown copy of 2026-12-15 NERSC AI software usage NAIRR workshop talk.pdf, made 2026-12-15. The original is the authority._
AI Software
Usage at NERSC

NAIRR Software Workshop
Dec 3rd 2024

1

NERSC AI Services Team
Steven Farrell, Shashank Subramanian,
Wahid Bhimji

NERSC: Mission HPC for the Dept. of Energy Office of Science

Large compute and data systems
● Perlmutter: ~7k A100 GPUs
● 128PB Community Filesystem ....

Broad science user base

● > 10,000 users,
● 1000 projects,

2

2

Building a Scientific AI ecosystem

Methods and Applications

Deployment

Empowerment

Automation

Interactivity

Software Frameworks and Libraries

Systems w/
Accelerators

• Deploy optimized hardware and software systems

o Work with vendors for optimized AI software (e.g. NCCL on Slingshot)

• Apply AI for science using cutting-edge techniques

o

“NESAP” and strategic projects - leverage lessons learned for broad ecosystem

• Empower and develop workforce through seminars, training and
schools as well as staff, student intern and postdoctoral programs

o Over 20 DL@Scale tutorials (e.g. SC18-23), 1000s of total participants

3

NERSC ML Survey

● Survey sent to all NERSC users
- captures their use both at
NERSC and elsewhere
● Every 2 years since 2018

○ >200 responses this year

2018

2024

4

4

Maturity

● Some shift towards

more mature
applications since
2022

● Still a lot of R&D
compared to in-
production

● 37% claim to have

AI “in production” for
science

5

2024

2024

Range of applications

6

7

AI Software

8

Need for AI at scale

Large problems

Large scale
training

9

User
challenges

Some free-text comments
[paraphrased]:
- Need for more resources
- Desire for comprehensive

software stacks

- Guidance on how to deploy

models

- Entry level training material
(inc on containers; batch
submission; performance..)

10

We also directly monitor user workload

● Instrument user python imports

○ Catches user imports whether they use

our modules or not (some data is missed
like jobs that hit wall-clock time)
○ Unique users >30x since 2017

● May-Nov 2024 Data:

>1k Unique PyTorch users

Twice as popular as Tensorflow

SciKit-learn remains popular
Significant usage of distributed DL

11

11

Conclusions

● NERSC has seen growth of AI in broad science user-base over the last decade

○ Now >1000 unique users of Deep Learning libraries
○ Shift in maturity and expertise towards production, but still need for
experimentation and demand for introductory training resources
● Standard frameworks (e.g PyTorch) and open source tools dominate

○ These frameworks have changed drastically over this period and others like

Jax are rising fast

○ Growth in using pre-trained models, generative AI, transformers etc. but

majority of use-cases (from survey results) involve other model
architectures, and training models from scratch.

○ Also significant need for interfacing with other scientific software/simulation.

● Opportunities for further analysis from direct workload monitoring

12

12


