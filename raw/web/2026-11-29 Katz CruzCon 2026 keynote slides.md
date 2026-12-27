---
url: https://zenodo.org/records/23482005/files/2026.10.22%20CruzCon%20talk.pdf?download=1
fetched: 2026-11-29
publisher: "Zenodo (Daniel S. Katz)"
published: 2026-10-22
original: 2026-11-29 Katz CruzCon 2026 keynote slides.pdf
license: "CC BY 4.0"
rehost: yes
---

_Markdown copy of 2026-11-29 Katz CruzCon 2026 keynote slides.pdf, made 2026-11-29. The original is the authority._
Research software engineering
and research software engineers:
Successes and challenges

Daniel S. Katz (d.katz@ieee.org,       @danielskatz@fediscience.org)
Chief Scientist, NCSA
Research Professor, Siebel School of Computing and Data Science
Research Professor, School of Information Sciences (iSchool)
University of Illinois Urbana-Champaign

CruzCon: Open Source for Research & Innovation
UC Santa Cruz
22 October 2026

https://doi.org/10.5281/zenodo.23482005

Why research software matters
Why research software matters

Understanding our universe
and our place in it

Engineering the modern world,
from the small to the large

Helping us study the most
complex system we know:
ourselves

Research computing, which has existed since the birth of computing itself,
is integral to enabling modern society and advancing the human condition

https://doi.org/10.5281/zenodo.23482005

Slide credit: Reed Milewicz

2

Research software

• Scholarly Research depends on research software*
• … is software that was created during the research process or for a research purpose in support

of research in any scholarly discipline**
– e.g., computational & data science and engineering

• … differs from traditional software, e.g.
– Complexity of the underlying domain
– Uncertainty of the outcomes of the research process – requirements and testing (V&V)
– Type of stakeholders involved (RSEs, researchers, funders, publishers, …)
– Languages (Python, R, C++, Fortran), software stacks, and tools used
– Environment – can include HPC, cloud, experimental, distributed systems, connected to instruments/data

sources

•

... is typically developed by domain experts and end-user developers

*Hettrick, 2014, It's impossible to conduct research without software, say 7 out of 10 UK researchers;
 Nangia & Katz, 2017, Track 1 Paper: Surveying the U.S. National Postdoctoral Association Regarding Software Use and Training in Research
**M. Gruenpeter et al., "Defining Research Software: a controversial discussion," Zenodo, September 2021.
https://doi.org/10.5281/zenodo.5504016

https://doi.org/10.5281/zenodo.23482005

3

A research and research software vision

• All research software that can be is open
• All research software is high-quality and robust
• All research software is findable, accessible, and usable & used by

others (for their own research)
– And is cited when it is used

• All contributors to research software are recognized for their work

– With good careers

• All research software is sustained as long as it is useful
• All research is reproducible

Note overlaps in terms of incentives and policies; all start with recognition of research software

https://doi.org/10.5281/zenodo.23482005

4

Software collapses

• Software stops working eventually if is not actively maintained
• Structure of computational science software stacks:

K. Hinsen, “Dealing With Software Collapse,” 2019.
https://doi.org/10.1109/MCSE.2019.2900945

1.

Project-specific software: software to do a computation using building blocks from the lower levels:
scripts, workflows, computational notebooks, small special-purpose libraries & utilities
2. Discipline-specific software: tools & libraries that implement disciplinary models & methods
3.

Scientific infrastructure: libraries & utilities used for research in many disciplines

4. Non-scientific infrastructure: operating systems, compilers, and support code for I/O, user

interfaces, etc.

• Software builds & depends on software in all layers below it; any change below may

cause collapse

https://doi.org/10.5281/zenodo.23482005

5

Research software sustainability

The process of developing and maintaining software that continues
to meet its purpose over time, which includes that the software
• adds new capabilities as needed by its users
•
•

responds to bugs and other problems that are discovered
is ported to work with new versions of the underlying layers,
including software as well as new hardware

https://doi.org/10.5281/zenodo.23482005

6

Research software engineer (RSE)
community

https://doi.org/10.5281/zenodo.23482005

7

Where research software comes from

• Significant fraction developed in research
• From the start of computing
– Software appears around 1948
– Research software (weather) in early 1950s
– Software engineering starting in late 1960s, mostly initially applied to operational software

(operating system, NASA flights, etc.)

• Researchers (faculty) generally don’t know good software practices
• Software engineers generally don’t understand research context
• Students & postdocs generally don’t know good software practices and don’t

stick around

• Some postdocs do stay, join staff (perhaps unofficially)
• Some staff with research understanding and software engineering skills develop

https://doi.org/10.5281/zenodo.23482005

8

Research Software Engineering and RSEs

Software
Engineering

Software
Engineer

Research Software Engineering

Researcher
Developer

RSE

Researcher

Research

https://danielskatzblog.wordpress.com/2019/07/12/super-rses-combining-research-and-service-in-three-dimensions-of-research-software-engineering/

https://doi.org/10.5281/zenodo.23482005

9

Collaborations Workshop 2012

• Lots of people already

doing this work
• No common title

✓ Research Software Engineer

(RSE)
• No community

✓ Associations/societies

• Not a profession

✓ Career paths, structure

Credit: Simon Hettrick

https://doi.org/10.5281/zenodo.23482005

10

14 years of RSEs

• Movement and term: Born in the UK

– Late 2013 UKRSE Association forms with ~50 members
– Now society, ~760 dues-paying members, ~7700-member community

• Also: Belgium, Germany, Netherlands,

Nordic, Australia/New Zealand, Chile, …

• And US-RSE (https://us-rse.org),

~4300 members across universities,
national labs, industry

• RSE-like DevLOG group in France (c2011)
• New associations now forming

– Africa, Asia, Argentina

• Associations work on local issues
collectively, and can coordinate

https://doi.org/10.5281/zenodo.23482005

11

Research Software Alliance (ReSA):
Organizing key stakeholders

https://doi.org/10.5281/zenodo.23482005

12

Research Software Alliance (ReSA)

• Vision: Research software and those who develop and maintain it are recognized and valued as

fundamental and vital to research worldwide

• Mission: to advance the research software ecosystem by collaborating with key influencers and decision

makers
Founded in 2019, fiscally sponsored by Code for Science & Society

•
• ReSA has recently

– Co-developed the FAIR for research software principles
– Expanded its global mapping of the international research software

community landscape

– Gathered global research software funders to set the agenda for sustainable

research software

• Leading to ADORE.software (Amsterdam Declaration on Funding

Research Software Sustainability)

•

Individual
Participation
– Receive our
newsletter

– Join the ReSA Slack
– Add to our funding

call database
– Join task forces

focused on specific
activities

– Collaborated in task forces on specific issues affecting the global research software community

https://www.researchsoft.org

https://doi.org/10.5281/zenodo.23482005

13

ReSA Organizational Members

https://doi.org/10.5281/zenodo.23482005

14

Research software challenges

https://doi.org/10.5281/zenodo.23482005

15

Research software challenges

• From a talk I gave in Dec 2015
as an NSF Program Director
(https://www.slideshare.net/slideshow/scientific-software-
challenges-and-community-responses/55911718)

• Since then

– Small changes in names
– Good progress in many
– Lots of work still to be done
– Plus, AI

https://doi.org/10.5281/zenodo.23482005

16

AI

https://doi.org/10.5281/zenodo.23482005

17

Journal of Open Source Software (JOSS)
& AI

https://doi.org/10.5281/zenodo.23482005

18

Journal of Open Source Software (JOSS)

• Started in 2016 to make it as easy as possible for authors to write software

papers, to enable citation credit

• Paper preparation (and submission) for well-documented software should take

no more than an hour

• Accepted software equivalent to accepted paper
• Use open-source practices, developer-friendly for authors, reviewers, editors

– GitHub issues for reviews
– GitHub notifications to invite reviewers
– Open collaborative discussion in reviews
– Editor community makes high-level decisions collectively
– Bot-driven commands, usable by authors, reviewers, editors, track editors

• More about JOSS (https://joss.theoj.org): Diehl et al., 2025, 10.31274/jlsc.18285

https://doi.org/10.5281/zenodo.23482005

19

JOSS papers

• 3680 papers published
• Currently publishing
30-50 papers/month
• Each is a short paper
about software,
pointing to that
software in an archival
repository and, at the
time of publication, in
a public Git repository

60

40

20

0

JOSS papers published per month, through 20 Aug 2026

https://doi.org/10.5281/zenodo.23482005

20

JOSS & AI

• AI is here – leading to
more code, more
quickly, but not more
quality or more human
creativity

0.8

0.6

0.4

0.2

0.0

Rejection rate before review

Month (mid 2016 – Aug 20 2026)

GenAI

New policy

• Aim of JOSS is to reward human work and creativity by supporting
publications that are tied to work in developing research software

• How much work is needed to be “worth” a paper?
• Used to say time and effort (>3 months of work, >1000 LOC)

– But GenAI makes LOC easy, without always having value

• Now, focus on identifiable human work and community practices
– JOSS paper now needs to include this, and explain where AI was used

https://doi.org/10.5281/zenodo.23482005

21

JOSS & bad use of AI

• AI used to generate
– New repository
– All the contents – code, LICENSE, README
– The JOSS paper

• JOSS AEiC quickly sees

– Paper is missing many newly required sections (AI builds “average” JOSS paper,

which is old?)

– README has lots of emojis
– Software is relatively simple
– Typically not really focused on a research challenge, but something more general
– No research impact

https://doi.org/10.5281/zenodo.23482005

22

Author work & AI

Potential benefits
• More and faster experimentation
Helps understanding new code
•
Improve docs and testing
•
• Multiply what a developer can do
•

Increase security through vulnerability
scans
Help evaluate PRs & issues

Erosion of skills
Decreased skill development
Perverse incentives
Ethical questions
Environmental impacts

Risks
•
•
•
•
•
• Widening gaps
•

Societal impacts

•

•

JOSS-specific
•

Check to help author know if work might be out of scope for JOSS and why
Check to help author know what work might be needed wrt review criteria

https://doi.org/10.5281/zenodo.23482005

23

Reviewer work & AI

Potential benefits
•

•

•

Helps understand code
Improve language in feedback
Preliminary checks of some review
items

Risks
•

Difficulty in reviewing AI-generated
code and text
Not wanting to spend human time
on work that wasn’t human
generated (breaking social
contract)
Danger of dependence on AI in
place of human judgement
Perverse incentives
Ethical questions
Environmental impacts

•

•

•

•

•

https://doi.org/10.5281/zenodo.23482005

24

Research Software Engineering
in the Age of Generative AI:
Building a Community Vision workshop
(25-27 March 2026, Edinburgh, UK)

https://doi.org/10.5281/zenodo.23482005

25

Workshop summary

• Funded by and co-led with Schmidt Sciences
• Built on ADSA and US-RSE Position Statement on Generative AI in the RSE

Workplace, which includes:
– Research software engineering work is people work
– GenAI is a tool, not a substitute for human judgment
– Sustainability and transparency matter more than ever

• Two major outputs:

– Research Software in an Age of AI-Assisted Development: Reflections from Edinburgh (open

questions from before the workshop, plus discussion on them during the workshop)

– Research Software Engineering in the Age of Generative AI: Building a Community Vision

report (workshop output)

https://doi.org/10.5281/zenodo.23482005

26

Workshop principles

The ultimate measure of the value of research software is the knowledge and
progress it enables

• The pursuit of knowledge is a human responsibility

• Engineering discipline is more important than ever

• Transparency and reproducibility remain mission-critical

• Software engineering is a function, not just a role

• Sustainability requires investment in people

https://doi.org/10.5281/zenodo.23482005

27

Needed work in 9 themes

Suggesting policies and narratives for research-performing institutions

1.
2. Developing a framework to discover, document and address costs, benefits, and risks
3. Understanding future incentives around publishing, preserving and crediting software
4. Verifying and validating research software
5. Defining pathways for the evolution of the research software engineers (RSE) role
6.
7. Developing a playbook for RSE managers and open-source software project leaders
8. Making GenAI accessible to all
9. Collaborating together across people, community, and disciplines, not just with AI

Identifying and developing necessary training

Also developed potential projects in each theme, potential projects, categorized by type
(pilot, study, training), size (S, M, L), and readiness

https://doi.org/10.5281/zenodo.23482005

28

Example project: Blog about the future role of RSEs

• S. Druskat, M. Barker, I. Cosden,
C. Geng, R. Haines, D. S. Katz, J.
Shingleton, B. van Werkhoven,
“Research Software Engineers in
the Age of GenAI: Same Value,
Changing Practice”

Image credit: Stephan Druskat, https://doi.org/10.5281/zenodo.20050753

https://doi.org/10.5281/zenodo.23482005

29

AI is changing the practice of RSEs & SEs

Verifying AI-generated software
against research purpose /
requirements / quality
↑
Designing software
↑
Writing code

Quality / Dependability / Security /
Sustainability Engineering
↑
Software Engineering
↑
Programming

RSE work

SE work

Credit: S. Druskat, D. S. Katz, J. Shingleton, R. Haines, I. Cosden, S. Gesing, “Research Software Engineering: Evolving Competencies, Practices and Interfaces in the Age of Generative AI,” BoF,
International Research Software Conference (IRSC), 7 Sep 2026, Sheffield, UK

https://doi.org/10.5281/zenodo.23482005

30

AI will not change the value of RSEs

Previous SE experience is crucial for
productivity gains & sustained quality
• Less experienced developers

– Significant short term productivity gains
– No skills improvement, dependency on

AI tools

– Without AI, productivity drops and does

not recover

• Experienced developers

– Smaller, stable and sustained

productivity gains

More people are building more software
• More systems, dependencies, data
• More to verify, integrate, maintain
• Practice shifts towards judgment, verification,

validation, etc.

• Need for architecture planning increases
Producing code is cheap.
• Knowing if it is correct, appropriate,
reproducible, worth sustaining is not.

• RSEs have this knowledge

– Combining research expertise and software

engineering expertise

– Critical and selective AI use
– More distrust of AI-generated results

The “GenAI-RSE paradox”: More generated code
→ more need for RSEs

Credit: S. Druskat, D. S. Katz, J. Shingleton, R. Haines, I. Cosden, S. Gesing, “Research Software Engineering: Evolving Competencies, Practices and Interfaces in the Age of Generative AI,” BoF,
International Research Software Conference (IRSC), 7 Sep 2026, Sheffield, UK

https://doi.org/10.5281/zenodo.23482005

31

Future role of RSEs

• RSE experience helps us deal
with the new challenges and
increased insecurities around
software quality that GenAI
brings

• RSE experience helps

sustainably leverage AI for the
productivity gains that it
promises, while maintaining
critical and responsible use

Image credit: Stephan Druskat, https://doi.org/10.5281/zenodo.20050753

https://doi.org/10.5281/zenodo.23482005

32

An RSE community vision & message

• RSE practice has changed and will continue to change
• RSEs need to adapt to sustain value
• Responsible use of AI in research software engineering needs support
• The RSE community should influence the discourse around AI in RSEng

• Suggestion: use these graphics and ideas to communicate the continued

importance of RSEs

https://doi.org/10.5281/zenodo.23482005

33

Catalyst Fund

https://researchsoftwarecatalyst.fund

Credit: Arfon Smith, Schmidt Sciences

• Funds tools-building, writing sprints, curriculum

development and training, conference
workshops, supporting communities of practice
• Edinburgh workshop project ideas are sources of

inspiration but not limits

• Individuals, informal teams, institutions, and

non-profits, anywhere, are eligible

• Exploratory fund: Up to 20 projects, <$50k, <6

months deadline later this year

• Impact fund; ~3-5 projects, <$200k, 6-12

months, not yet funded

https://doi.org/10.5281/zenodo.23482005

34

RSEs, RSEng, and AI:
Future questions

https://doi.org/10.5281/zenodo.23482005

35

Open research software engineer questions

• Does an RSE want to be a producer or a designer or a crafter?

• Does an RSE want to be a manager or creator or a reviewer?

• If advanced RSEs can use AI effectively in their work based on their
experience, how do we ensure new RSEs gain sufficient experience?
– Will we have junior RSEs, or will they be replaced by AI?
– What will the RSE pipeline look like?

https://doi.org/10.5281/zenodo.23482005

36

Open research software engineering questions

• What’s the value of software source code?
– Are prompts the next level of abstraction?
– Will future RSEs read source code?

• How do we support reproducibility?

– LLMs aren’t deterministic
– What does reproducible mean? (what is correct?)

• What happens if/when tokens become much more expensive?

https://doi.org/10.5281/zenodo.23482005

37

RSEs and researchers

• The average researcher can do simple coding with AI and without RSEs
– They may think that this is “Research Software Engineering” (constructing good

research software)

– This leads them to do tasks beyond simple coding, creating more

complex/complicated outputs

• Possible consequences

– Will RSEs have to fix software as it gets more complicated, without being involved in

the design and initial phases?

– Will RSEs have an entry point to researchers to start new collaborations?

https://doi.org/10.5281/zenodo.23482005

38

Summary

https://doi.org/10.5281/zenodo.23482005

39

AI adds speed, but …

• Software does not write itself: the narrative that it does pushes funders back

towards funding infrastructure only

• Software engineering is not the same as writing code: AI may write code well in

places; that is not the same as doing software engineering

• Expertise matters more than ever: experts are augmented by AI, not replaced by

them, and the work cannot be delegated wholesale

• Research software has always been important and has never been sufficiently

supported; AI tweaks the first and doesn’t change the second

• Relationships and trust still matter: research is social, not just focused on outputs
• Speed alone isn’t sufficient

Credit: Discussion for an EVERSE talk & panel next month with Michelle Barker, Caterina Doglioni, Guido Juckeland, and Giacomo Peru

https://doi.org/10.5281/zenodo.23482005

40

Credits
Ideas and content based on talks from and discussions with many people
• Arfon Smith
• ReSA community, including Michelle Barker
• Edinburgh workshop, including Stephan Druskat
• JOSS community
• US-RSE and wider RSE communities
• Discussion for an EVERSE talk & panel next month with Michelle Barker,

Caterina Doglioni, Guido Juckeland, and Giacomo Peru

• Neil Chue Hong, Simon Hettrick, James Hetherington, Rob Haines, Ian

Cosden & Kenton McHenry for RSE discussions

https://doi.org/10.5281/zenodo.23482005

41


