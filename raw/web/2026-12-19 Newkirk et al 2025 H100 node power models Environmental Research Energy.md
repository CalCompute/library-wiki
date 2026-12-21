---
url: https://www.osti.gov/servlets/purl/3484620
fetched: 2026-12-19
publisher: "Environmental Research: Energy (OSTI copy)"
published: 2025
original: 2026-12-19 Newkirk et al 2025 H100 node power models Environmental Research Energy.pdf
rehost: yes
---

_Markdown copy of 2026-12-19 Newkirk et al 2025 H100 node power models Environmental Research Energy.pdf, made 2026-12-20. The original is the authority._
Lawrence Berkeley National Laboratory
LBL Publications
Title
Empirically-calibrated H100 node power models for accurate AI training energy
estimation
Permalink
https://escholarship.org/uc/item/39f7p4vn
Journal
Environmental Research Energy, 2(4)
ISSN
2753-3751
Authors
Newkirk, Alex C
Fernandez, Jared
Koomey, Jonathan
et al.
Publication Date
2025-12-31
DOI
10.1088/2753-3751/ae2486
Copyright Information
This work is made available under the terms of a Creative Commons Attribution
License, available at https://creativecommons.org/licenses/by/4.0/
Peer reviewed
eScholarship.org Powered by the California Digital Library
University of California

PAPER • OPEN ACCESS You may also like
Empirically-calibrated H100 node power models -How to estimate carbon footprint when
training deep learning models? A guide
and review
for accurate AI training energy estimation
Lucía Bouza, Aurélie Bugeau and Loïc
Lannelongue
-The cost of computing
To cite this article: Alex C Newkirk et al 2025 Environ. Res.: Energy 2 045016 Mark Klimek and Keith Pearce
-Quantum Enhanced Josephson Junction
Field-Effect Transistors for Low-Energy
Power-Efficient Microelectronics
Applications
View the article online for updates and enhancements.
Wei Pan
This content was downloaded from IP address 128.3.22.121 on 25/08/2026 at 23:38

Environ.Res.:Energy2(2025)045016 https://doi.org/10.1088/2753-3751/ae2486
PAPER
Empirically-calibrated H100 node power models for accurate AI
OPENACCESS
training energy estimation
RECEIVED
11August2025 AlexCNewkirk1,2,∗,JaredFernandez3,JonathanKoomey4,ImranLatif5,EmmaStrubell3,
REVISED ArmanShehabi6andConstantineSamaras2,7,8
20November2025
1 BuildingTechnologiesandUrbanSystems,EnergyTechnologiesArea,LawrenceBerkeleyNationalLaboratory,Berkeley,CA,United
ACCEPTEDFORPUBLICATION
26November2025 StatesofAmerica
2 DepartmentofEngineeringandPublicPolicy,CarnegieMellonUniversity,Pittsburgh,PA,UnitedStatesofAmerica
PUBLISHED 3 SchoolofComputerScience,CarnegieMellonUniversity,Pittsburgh,PA,UnitedStatesofAmerica
8December2025
4 KoomeyAnalytics,SanFrancisco,CA,UnitedStatesofAmerica
5 ComputingandDataSciencesDirectorate,BrookhavenNationalLaboratory,Upton,NY,UnitedStatesofAmerica
Originalcontentfrom 6 EnergyAnalysisandEnvironmentalImpactsDivision,EnergyTechnologiesArea,LawrenceBerkeleyNationalLaboratory,Berkeley,
thisworkmaybeused
CA,UnitedStatesofAmerica
underthetermsofthe
CreativeCommons 7 DepartmentofCivilandEnvironmentalEngineering,CarnegieMellonUniversity,Pittsburgh,PA,UnitedStatesofAmerica
Attribution4.0licence. 8 WiltonE.ScottInstituteforEnergyInnovation,CarnegieMellonUniversity,Pittsburgh,PA,UnitedStatesofAmerica
∗
Anyfurtherdistribution Authortowhomanycorrespondenceshouldbeaddressed.
ofthisworkmust
E-mail:acnewkirk@lbl.gov
maintainattributionto
theauthor(s)andthetitle
ofthework,journal Keywords:AIenergyuse,acceleratorpowerdemand,computationalinfrastructurerequirements
citationandDOI.
Abstract
Accuratelyquantifyingtheenergyuseofartificialintelligence(AI)trainingiscriticalforinfrastruc-
tureplanning,carbonaccounting,andsustainabledatacenteroperation,butfewstudieshavedir-
ectlymeasuredthepowerconsumptionofproductionworkloadsoncontemporaryhardware.By
combiningempiricalmeasurementsfromBrookhavenNationalLaboratoryduringAItraining
on8-graphics-processing-unitH100systemswithopen-sourcebenchmarkingdata,wedevelop
statisticalmodelsrelatingcomputationalintensitytonode-levelpowerconsumption.Wemeas-
urethegapbetweenmanufacturer-ratedthermaldesignpower(TDP)andactualpowerdemand
duringAItraining.Ouranalysisrevealsthatevencomputationallyintensiveworkloadsoperateat
only76%ofthe10.2kWTDPrating.Ourarchitecture-specificmodel,calibratedtofloating-point
operations,predictsenergyconsumptionwith11.4%meanabsolutepercentageerror,significantly
outperformingTDP-basedapproaches(27%–37%error).Weidentifieddistinctpowersignatures
betweentransformerandconvolutionalneuralnetworkarchitectures,withtransformersshowing
characteristicfluctuationsthatmayimpactgridstability.Theseresultsprovideameasurement-
groundedbasisforimprovingAItrainingenergyestimates,enablingmorereliableinfrastructure
sizing,costprojections,andenvironmentalimpactassessments.
1.Introduction
1.1.Backgroundandmotivation
The increased capabilities of artificial intelligence (AI) applications have led to their rapid integration
into business and consumer ecosystems. This demand has been accompanied by large-scale investment in
the data centers [1]. Properly anticipating the significant power and transmission infrastructure needs of
future data center facilities, as well as assessing their growing environmental impact, depends on accur-
ately measuring hardware power consumption and understanding how AI computation differs from tra-
ditional enterprise workloads.
AI can refer to any applications where analytic insights, novel images, or text are generated through
computer algorithms, as well as image classification, natural language processing, and advanced automa-
tion. When we refer to AI here, we are specifically discussing the computationally intensive applications
built on machine learning (ML) techniques. Innovations of the last decade such as deep-neural-nets
(DNNs) [2] and the transformer architecture [3] have enabled both greater performance in AI models
©2025TheAuthor(s).PublishedbyIOPPublishingLtd

Environ.Res.:Energy2(2025)045016 ACNewkirketal
and greater computational efficiency on parallel hardware. These advancements repeatedly illustrated ‘the
bitter lesson’ of AI research: the most dramatic performance improvements have been seen in ‘methods
that continue to scale with increased computation, even as the available computation becomes very great’
[4] including deep learning techniques. This scaling relationship between computation and capability has
profound implications for facility infrastructure, as improvements in model performance have consist-
ently been reinvested in larger models with greater computational demands.
Modern AI systems are composed from three fundamental inputs: datasets that contain informa-
tion about our world, algorithms that process that information, and physical computer infrastructure
to implement the data processing algorithms [5]. Training data, which can vary from physical modeling
parameters to natural language to images, are vectorized [6] (converted into a column of numeric val-
ues). This vector object can then be transformed using matrix operations. This is the mechanical core of
DNN AI, the weightings and matrix operations are derived to best predict an output given some input
data. A relevant feature of this computation is its floating-point simplicity compared to conventional
high-performance computing (HPC) workloads; while each individual operation is relatively straightfor-
ward, a tremendous quantity of these operations must be performed.
Initially the model has either no weighting or random weightings, developing the final relationships
between input and output data entails feeding the training set through the model, evaluating the pre-
dictive performance, adjusting the parameters, and repeating. Once developers have built an optimized
model, they can then feed it queries and receive outputs based on its internal weightings. The process of
developing the model weights is known as ‘training’ the model, while querying a completed model and
receiving output is known as ‘inference’. The key insight from this is that AI applications require large
quantities of mathematical operations that are not individually complicated, which makes them uniquely
suited to parallel computation hardware.
Transformer architecture DNNs benefit from a variety of parallelization techniques including data
parallelism, pipeline parallelism (PP), and tensor parallelism (TP) 9 [7], which unlock increased compu-
tational performance. Logic chips optimized for AI related workloads are sometimes collectively referred
to as AI accelerators/accelerated processors or ‘AI Chips’ [8]. The most common type of accelerator
is the graphics-processing-unit (GPU), but there are a variety of accelerator architectures. For a more
detailed discussion of the AI hardware stack, see appendix A. Each parallelism technique affects hard-
ware utilization differently: TP shards the matrix operations for an individual layer across devices, PP
distributes model layers across devices, while context parallelism (CP) (and sequence parallelism) divides
attention operations across GPUs to reduce memory requirements for processing long sequences [9].
The bulk of the computational performance supporting AI is delivered by AI accelerators. Groups of
AI chips are typically integrated with one of more central-processing-units (CPUs) to coordinate work-
loads, supervise data transfer, and interface with other systems, as well as significant memory systems,
and high-bandwidth networking components. This bundle of hardware is often referred to as a compute
node, a term analogous to server, with a group of nodes referred to as a cluster.
Electricity use in data centers is largely driven by the servers, data storage, and networking equip-
ment they house. Computation generates resistive heat, which must be removed from the data center
to maintain equipment reliability and longevity. The total electricity use of the facility is directly related
to the electricity used by the information technology (IT) equipment, which is why accurately assessing
IT electricity use in these facilities is critical. Analyses of total data center electricity use have tradition-
ally characterized the non-IT electricity use in data centers using a ratio called power usage effectiveness
(PUE).
PUE is defined as the total electricity use of the facility divided by the IT electricity use of the facility
measured at the plug. It is a ratio that is always larger than 1.0, and the fraction above 1.0 represents the
losses and electricity consumed by external fans, pumps, power distribution, and cooling (generally char-
acterized as ‘infrastructure electricity use’). The form of this ratio embodies the primacy of IT electricity
use in the total electricity used by the facility. If IT electricity use goes up, the infrastructure electricity
use goes up in direct proportion, all other things being equal. Errors made in assessing IT electricity use
therefore compound across any model or measure of facility energy use.
Our analysis focuses specifically on IT electricity use for several reasons. First, operating electricity
has historically dominated data center environmental footprint, accounting for over 90% of lifecycle
9Tensorsaremathematicalobjectsthatsatisfycertaintransformationrelationshipsconceptuallysimilartovectorsandmatrices.
Tensorsarecommonlyusedinphysicsandengineering,andcomputingtheirtimeevolutionrequiresmatrixoperationsakinto
machinelearning.Accordingly,thetermtensorissometimesshorthandusedtodescribeoperationsofthiskindandtosignifyhard-
wareoptimizedfortheseapplications,e.g.TensorFlow,Tensor-Processing-Unit,etc.
2

Environ.Res.:Energy2(2025)045016 ACNewkirketal
emissions [10], although this share will decline as grids decarbonize [11–14]. While estimates of IT hard-
ware embodied emissions have significant uncertainty [15–17], previous analyses of enterprise computing
equipment found embodied carbon accounts for only 2%–8% of lifecycle emissions [18]. This opera-
tional dominance is likely applicable for AI hardware given its high utilization and power density com-
pared to conventional servers. Life-cycle assessment of tensor processing units estimated that operational
emissions accounted for 90% of total emissions in the baseline case, dropping to 70% when accounting
for zero-carbon power purchase agreements [19–21].
Second, facility siting, and by extension the carbon and water intensity of electricity supply [22]
and the feasibility of free cooling, is the primary determinant of a data center’s overall environmental
footprint [23]. As infrastructure energy use scales directly with IT load (i.e., cooling load scales with the
waste heat generated by the IT hardware), accurate assessment of IT electricity use is fundamental to
understanding both total facility energy consumption and environmental impact. Accordingly, this work
prioritizes developing robust estimates of IT power demand during AI training.
2.EstimatingAIelectricityuse
Historically, most assessments of AI related energy use have focused on the training of AI models. This
in part stems from the distinctive profile of the physical hardware: training occurs on specialized, heat-
dense processors in hyperscale facilities. While these scale and finite boundary characteristics are often
perceived as making it straightforward to model and attribute energy use to the training of a particular
model, in reality this process is considerably more complex and challenging than commonly understood
[24]. It also reflects industry norms; hyperscale cloud providers typically bill ML training customers
according to the number of accelerated chips they provide and their hours of use. Thus, GPU-hours
serves as industry shorthand for model scale alongside parameter count.
One approach to modeling AI training energy use is based on empirically measured power draw of
key hardware components [25–28] multiplied either by total mathematical operations [29] or by GPU-
hours [30, 31]. As models have increased in size, so too have the upfront capital costs of training [32],
and the ability to operate these facilities efficiently has become a key source of competitive advantage
with publicly available information becoming scarce. Methodologically rigorous estimates of AI energy-
use often rely on proprietary power draw data [11, 33, 34].
In practice, many estimates of AI training power consumption multiply the manufacturer rated
maximum power draw (also referred to as thermaldesignpower or (TDP)) of AI chips [35] or servers
[36] by the reported training time (typically in GPU-hours) of a given model [37, 38]. This reflects
data availability, as real time power measurements are not typically retrievable months or years after
training has occurred [30], and multiplying GPU-hours by chip TDP is a straightforward modeling
approach. These models will then multiply this output power by a parameterized PUE to arrive at a total
energy footprint. These studies typically link their power estimates to a spatial-temporal analysis of car-
bon emissions [39]. Meta estimates the carbon footprint of training their LLAMA models through this
chip TDP and GPU-hours approximation [40, 41]. Calibrating these estimates with empirical ground-
ing serves to shed further light on the energy footprint of AI applications, and improve model accuracy
[42]. While performance benchmarks have been proposed and implemented in the industry [43], train-
ing benchmarks have not kept pace with commercial system scale up [44].
Scholars typically either report the individual chip level energy performance [45, 46], or aggregate
facility level power draw [35]. Data center energy use model validation requires chip, node, and system-
level power measurement [26], and while GPU-level energy performance is well specified [33], nodes
and clusters are not. Reliable documentation of node-level hardware performance for current generation
workloads and servers is scarce, meaning even knowledgeable industry actors having to rely on rules-
of-thumb in their estimates of in-use node power draw [47]. Our work addresses this gap for current
generation hardware by developing an empirically calibrated statistical model of H100 node power draw
during training. While this work primarily focuses on the energy footprint of training, see Appendix B
for an overview of inference energy use and associated literature.
This paper makes the following primary contributions to the field: We analyze an integrated data-
set of empirical measurements of AI training power demand on a single node combined with open-
source training data on comparable workloads across single and multi-nodal training configurations.
Through this analysis, we find that actual power draw consistently remains well below thermal design
TDP, with even computationally intensive workloads drawing on average no more than 76% of TDP.
We then use these data to develop an empirically calibrated statistical model of 8-GPU H100 DGX
node-level power draw based on floating-point operations (FLOPs) per node, which achieves 11.5%
mean absolute percentage error (MAPE) in predicting training workload power draw across our test
3

Environ.Res.:Energy2(2025)045016 ACNewkirketal
workloads—significantly outperforming TDP-based approaches which result in errors of 27–37%. Our
analysis revealed distinct power signatures between convolutional neural network (CNN) and trans-
former architectures and characterized how node-level power demand varies with training configuration.
Finally, we discuss these findings in the context of the energy system, identifying key drivers of uncer-
tainty in future efforts to assess the energy footprint of AI computation.
3.Methods
Our empirically calibrated statistical analysis relies on a dataset constructed by combining two comple-
mentary sources of AI training power measurements. The first consists of detailed empirical measure-
ments collected at Brookhaven National Laboratory (BNL), which include time-series data of node-level
power demand on an 8 NVIDIA H-100 DGX during AI training benchmarks, as well as node idle power
and GPU stress test data. Complete documentation of these measurements and the raw time-series data
are available in Latif etal [48]. Those measurements were collected on a single-node, and so may not
generalize to the multi-nodal training parallelization which defines the industry [49, 50], where data
communication introduces additional complexity [51]. To address this limitation, we integrated the BNL
data with open-source multi-node training data for comparable workloads, creating a dataset that spans
both single-node and distributed training environments. Using these data, we developed a novel statist-
ical model of node-level average power demand during AI training.
Training power draw data were collected from MLPerf®Trainingv4.0 [52] power measurement sub-
mission by SustainableMetalCloud (SMC)10. Initial data were retrieved on August 12th, 2024, from run
IDs 4.0–0090 through 4.0–0096 (excluding 4.0–0093). We selected these open-source data due to the
mixture of workloads and training configurations. We only analyzed the training runs which had a direct
workload proxy to the BNL data, namely image classification (Resnet) and NLP (GPT3-175 and Llama).
Training workloads without analogues in the BNL data we included in the validation set.
The hardware configuration of the SMC nodes does differ from the node at BNL. Both are dedicated
DGX accelerated AI training servers with 8 NVIDIA H100-SXM5-80 GB GPUs. The manufacturer rated
TDP for these systems is 10.2 kW [53]. SMC nodes employ two IntelXeonPlatinum8462-Y model pro-
cessors as supervisory CPUs, and are specified as containing 2000 GB of memory per server. In contrast,
the BNL model contains 1500 gigabytes of memory and the supervisory CPUs are AMDEPYC9354.
Additionally, the SMC nodes are connected by NVIDIA specified Infiniband interconnect fabric. These
are the differences available in publicly available documentation, without detailed bills-of-material we
can only approximate differences between the hardware. Additionally, SMC nodes recorded power meas-
urements approximately every two seconds, compared to the 5 min interval for the BNL data. While
non-trivial, we can account for these differences through our choice of statistical techniques.
When error terms are correlated within clusters but independent across clusters, then conventional
standard errors, which assume independence between all observations, will contain statistical bias [54].
We know our data contains some of these confounding factors, such as the differences in hardware con-
figurations. Cluster-robust standard errors are designed to allow for correlation between observations
within cluster [55]. Additionally, an unweighted regression of our data would in practice weigh the
estimator towards the workloads with the fastest measurement interval and most nodes. To address these
issues, we performed a weighted regression with robust clustered standard errors. Note that clustered
standard errors do not affect the estimated parameter, just the estimation of the errors. We will now dis-
cuss our model specification and interpretation in greater detail.
4.Modelspecification
Our objective was to develop a statistical model that could predict node-level power-draw across differ-
ent AI training workloads and system configurations. To develop this model, we began by considering
the physical structure of power consumption in an AI training server. For a more detailed discussion of
AI specialized IT hardware and facility characteristics see appendix A.
A server consists of several components that contribute to total power consumption. These compon-
ents include logic elements that perform computations, memory systems that store data and intermediate
results, and interconnect fabric that enables communication between them. When training an AI model,
10MLPerf®Trainingv4.0Powermeasurementbenchmark.Retrievedfromhttps://github.com/mlcommons/training_results_v4.0/tree/
main/smc/resultson12August2024,entries4.0–0090,4.0–0091,4.0–0092,4.0–0094,4.0–0095,4.0–0096.TheMLPerfnameandlogo
areregisteredandunregisteredtrademarksofMLCommonsAssociationintheUnitedStatesandothercountries.Allrightsreserved.
Unauthorizedusestrictlyprohibited.Seewww.mlcommons.orgformoreinformation.
4

Environ.Res.:Energy2(2025)045016 ACNewkirketal
the primary computation occurs in the parallel logic hardware, in our case the GPUs, which account for
the largest share of power demand in a node [56]. Note that NVIDIA specified DGX servers contain 12
fan modules ‘behind the meter’. While not strictly IT load in the ideal theoretical definition PUE, for the
purposes of metering the power supplied to a server or rack, this demand is bundled with the computa-
tional components.
At the most basic level, a server’s total power demand (Y) can be understood as the sum of power
| consumed | by its constituent | components: |     |     |     |     |
| -------- | ------------------ | ----------- | --- | --- | --- | --- |
∑
|     |     |     |     | Y=  | P. i | (1) |
| --- | --- | --- | --- | --- | ---- | --- |
i∈C
Let set C represent the power-consuming components in a server: GPU accelerators (G), supervisory
logic (U), memory and storage systems (D), interconnect (I), and cooling fans (F),
C={G,U,D,I,F}. (2)
While each component in set C could theoretically be measured independently, our data records
aggregated power measured at the node level. The total power demand of computational hardware fun-
damentally scales as some function of the number of operations it performs (x) [57, 58]. For each com-
| ponent i | in set C, we can | express this | relationship |      | as:  |     |
| -------- | ---------------- | ------------ | ------------ | ---- | ---- | --- |
|          |                  |              |              | P =ϕ | (x). | (3) |
|          |                  |              |              | i    | i    |     |
Logic chips, as the physical substrate performing the operations, have the most intuitive connection
between operations and power draw, though the practical scaling relationship demonstrates complex-
ity [59]. The other components in a server11 can have more complex relationships with computational
load. In some cases, such as embedded fans, these relationships are theoretically straightforward: cooling
load scales with heat generation, which results from resistive losses in electrical components, creating a
linear relationship between single-speed fan power and the electricity consumed by other components
(assuming no external cooling infrastructure). This is a first order approximation, for a more detailed
| discussion | of fan power, | see appendix | C.  |     |     |     |
| ---------- | ------------- | ------------ | --- | --- | --- | --- |
The power demands of memory and interconnect components have more complex scaling behavior.
These components both enable and respond to logical operations—memory must store inputs and inter-
mediate results, while interconnect facilitates data transfer between components. This means they may
scale independently with total operations, they may be dependent on logic chip computation, or they
may be a mixture of direct or indirect dependencies. While future work could illuminate these com-
plexities through component-level submetering, for our purposes modeling aggregate node power as a
function of computational intensity captures these interactions while remaining tractable.
| Therefore, | the total power | supplied | to a | server | can be expressed | as: |
| ---------- | --------------- | -------- | ---- | ------ | ---------------- | --- |
∑
|     |     |     |     | Y=  | ϕ (x). |     |
| --- | --- | --- | --- | --- | ------ | --- |
i (4)
i∈C
A finite piece of hardware can only perform some maximum quantity of operations within a given
time [60]; more prosaically there would be some physical limit of computations where a processor would
generate more heat than cooling systems could dissipate, causing thermal runaway and destroying the
hardware. While individual components may scale differently with computational load—some linearly
up to a hard limit, others asymptotically approaching a maximum—all must eventually reach some finite
| maximum | power. Therefore, | for any | component | i:   |       |     |
| ------- | ----------------- | ------- | --------- | ---- | ----- | --- |
|         |                   |         |           | P ⩽P | .     | (5) |
|         |                   |         |           | i    | i,max |     |
ϕ (x)
The exact functional form of i may vary by component type [59], see appendix C for a more
detailed discussion, but the aggregate node power demand will be bounded by the sum of these com-
| ponent maxima | at computational | saturation, |     | a quantity | we define | as (P comp ): |
| ------------- | ---------------- | ----------- | --- | ---------- | --------- | ------------- |
∑
|     |     |     |     | Y⩽  | P   |     |
| --- | --- | --- | --- | --- | --- | --- |
i,max (6)
i∈C
11InthecaseofanAIserverthisincludesthesupervisorylogicdeviceswhichcoordinatedifferentserverelementsbutdonotthem-
selvesconductthetrainingcomputations.
5

| Environ.Res.:Energy2(2025)045016 |     |     |      |       |     |        | ACNewkirketal |     |
| -------------------------------- | --- | --- | ---- | ----- | --- | ------ | ------------- | --- |
|                                  |     |     |      |       | ∑   |        | ∑             |     |
|                                  |     |     | P    | = lim |     | ϕ (x)= | P .           |     |
|                                  |     |     | comp |       |     | i      | i,max         | (7) |
|                                  |     |     |      | x→∞   | i∈C |        | i∈C           |     |
There are several candidate functional forms which could describe this system. The simplest spe-
cification assumes the server begins at some idle power (P ) at zero computational demand, and then
idle
approaches some asymptotic limit as (P max ) as computational demand increases. The difference between
P and P is then P , with the parameter α governing the steepness of the transition:
| max idle |     | comp |     |     |      |         |     |     |
| -------- | --- | ---- | --- | --- | ---- | ------- | --- | --- |
|          |     |      |     | Y=P | +P   |         | x . | (8) |
|          |     |      |     |     | idle | compα+x |     |     |
We hypothesize that the actual power behavior follows a sigmoid function, as illustrated by
equation (9). In this formulation, total power (Y) depends on the baseline power draw of an idle server
(P ), the maximum additional power draw from active components (P ), the quantity of opera-
| idle |     |     |     |     |     |     | comp |     |
| ---- | --- | --- | --- | --- | --- | --- | ---- | --- |
tions being performed (x), an operations threshold (x ) governing the midpoint of demand saturation
o
and a parameter (k) controlling the steepness of transition at which active power approaches the satura-
tion value. Y,P , and P would be in units of Watts, x and o would be in units of operations, and k
idle comp
| would be dimensionless, |     |     |     |     |         |                 |     |     |
| ----------------------- | --- | --- | --- | --- | ------- | --------------- | --- | --- |
|                         |     |     |     |     |         | e(x−x0)/k       | .   |     |
|                         |     |     |     | Y=P | idle +P | comp1+e(x−x0)/k |     | (9) |
This specification captures several important physical characteristics of the system. The offset para-
meter x represents a threshold of computational operations that can be performed using hardware
0
resources already active for system maintenance and monitoring. Below this threshold, the marginal
power demand for additional operations is minimal, as these calculations can be performed by other-
wise underutilized cores which have been activated to perform for basic system functions. The parameter
k determines how sharply power demand increases once operations exceed this threshold, reflecting how
| quickly the system | transitions | from | idle | to active | states. |     |     |     |
| ------------------ | ----------- | ---- | ---- | --------- | ------- | --- | --- | --- |
While the sigmoid model might better represent the underlying physics of the system, particularly at
low computational loads, it requires estimating additional parameters that present challenges with our
limited empirical dataset. Each additional parameter introduces greater uncertainty and increases over-
fitting risk, especially when working with measurements across heterogeneous hardware configurations.
The multicollinearity between transition parameters (k and x ) further complicates estimation, as differ-
0
ent combinations can produce similar curve shapes, creating ridge issues in the optimization landscape.
Given these constraints, we prioritize robust estimation of the asymptotic power limit (P ), which
max
directly informs infrastructure planning and energy forecasting. Since both functional forms converge to
similar asymptotic limits as computational demand saturates, their practical difference lies primarily in
how they model the transition from idle to active states. To determine which specification better serves
our purpose, we evaluate both the asymptotic and sigmoid models using out-of-sample prediction accur-
acy as our primary metric, focusing specifically on each model’s ability to generalize across different AI
architectures and training configurations. This approach emphasizes practical utility for energy forecast-
| ing rather than | theoretical | elegance. |     |     |     |     |     |     |
| --------------- | ----------- | --------- | --- | --- | --- | --- | --- | --- |
We selected FLOPS as our measure of computational intensity. While parameter count provides a
consistent measure of model scale, it inadequately captures the computational complexity that drives
node-level power demand. Parameters fail to account for architectural differences in operations per
parameter, hyperparameter impacts, parallelization strategies, activation functions, memory access pat-
terns, and communication overhead. Another potential proxy for computational demand is the expec-
ted required FLOPS to train a given model (M). FLOPS directly represents the arithmetic operations
required during training, providing a more precise measure of computational demand. For transformer
architecture models, we adopted the established methodology from Narayanan etal (2021), which
accounts for the specific computation patterns in these architectures, as shown in equation (10):
( )
|     |     | M   | =96×B |        | ×S×L×H2× |     | 1+ S + V | (10) |
| --- | --- | --- | ----- | ------ | -------- | --- | -------- | ---- |
|     |     | LLM |       | global |          |     | 6H 16LH  |      |
where B is the global batch size, S is sequence length, L is the number of layers, H is hidden dimen-
global
sion size, and V is vocabulary size. The coefficient 96 represents six operations per non-embedding para-
meter in both forward and backward passes (2 × 3 × 16), as empirically determined by Narayanan etal
(2021). Note as is documented in the configuration files, global batch sizes for the language models were
adjusted according to parallelization hyperparameters. Global batch size (B ) was selected according
global
| to the relationship | defined | in equation |     | (11):  |      |             |     |      |
| ------------------- | ------- | ----------- | --- | ------ | ---- | ----------- | --- | ---- |
|                     |         |             |     | B      | =B   | × TotalGPUs |     |      |
|                     |         |             |     | global | mini | TP×CP×PP    |     | (11) |
#
6

Environ.Res.:Energy2(2025)045016 ACNewkirketal
where B is the minibatch size, TP, CP, and PP are tensor, context, and PP respectively. These paral-
mini
lelization strategies distribute computation across hardware resources in fundamentally different ways:
TP splits individual operations across devices, CP processes different sequences independently, and PP
assigns different network layers to separate devices Note that the benchmark submission LLM work-
loads adjusted global batch size based on their parallelization choices, creating an inherent interaction
that cannot be isolated. While this collinearity prevents modeling each parallelization strategy’s inde-
pendent effect, our FLOPS-based computational proxy incorporates these factors through their collective
impact on the derived global batch size calculation.
For CNNs, we calculated FLOPS based on the computational requirements of specific architectures,
adjusted for image dimensions and accounting for both forward and backward passes [61], as defined in
equation (13):
( )
M =3×M × Itrain 2×B (12)
CNN image 224 global
where M is the required FLOPS per image per forward pass for a particular model given a stand-
image
ard 224 × 224 input, I is the sidelength of the image in the training set, and B is the global
train global
batch size. Image size was sourced from the workload documentation, and M was sourced from the
image
research literature [62]. We then divided these estimates of the required operations for an individual iter-
ation of a given model by the number of nodes to get the effective FLOPS-per-node in a given work-
load (M ), which we use as our computational proxy (x). This metric enables meaningful comparison
eff
across architectures by capturing how model complexity, batch size, and parallelization jointly influ-
ence node-level power demand. All architectural parameters (hidden dimensions, layer counts, etc.) were
sourced directly from the relevant model cards or benchmark workload documentation, while train-
ing hyperparameters (learning rate, batch size, etc.) were extracted from the benchmark configuration
files. It is also noteworthy that effective FLOPS may not be ideal, as the energy intensity of operations
can vary at a macro-system [42] and chip-level operational [63] level. A summary table of the archi-
tectural and hyperparameter values used for each workload is available in appendix D. A review of the
literature on empirical scaling laws suggested that computational demand scales with the log of com-
putational intensity [64–66]. This is the underlying physical model we statistically approximate: average
node-level power draw (Yˆ) approaches an asymptotic limit, the sum of idle power and estimated active
power (β ), as the log of computational intensity (x) increases. This asymptotic model specification is
comp
shown in equation (13):
Yˆ=P +β log(x) . (13)
idle compα+log(x)
Note that this is an estimate of IT power, and does not include power switching losses, cooling load,
or any other infrastructure energy use. While these are key considerations for assessing the environ-
mental footprint of a given data center or AI model, they scale with IT demand [67]. We compared
these IT power estimates to the sigmoid specification in equation (9).
Each of the nine workloads differed in the time required to complete training.The SMC data were
sampled every 2 s while BNL measurements were taken at 5 min intervals, creating potential bias. Rather
than discard data through downsampling to standardize measurement frequency, we preserved all obser-
vations and addressed these sampling biases through proportionate weighting scheme. We applied a
weighting factor of 1/n to each observation within a workload, where n represents the total number
of observations for that particular workload, ensuring that the cumulative weight of each workload
summed to 1 regardless of its sampling frequency or duration. This ensures each training run contrib-
utes equally to our parameter estimates regardless of its duration, sampling frequency, or number of
nodes. To evaluate the cluster robustness of our coefficients and standard errors, we clustered by indi-
vidual workload.
We took the raw .csv and .txt time series of the power draw for each node training each of our
workloads, and read them into statistical software, giving each individual node a unique identifier.
Measurements were time-tamped according to time since training began. Interconnect power use in
multi-nodal systems was allocated by dividing the total interconnect power use for each workload repor-
ted in the MLPerf submission by the number of nodes conducting training. For the transformer archi-
tecture models (GPT-3 and Llama), we sourced parallelism factors and batch size data from the MLPerf
configuration files accompanying the SMC submissions, and from the experimental setup documentation
for the BNL runs. Our final data set contains 11 6646 individual node-power draw observation across 9
different workloads. We performed the regressions in R, with the relevant code and our raw data avail-
able in [repository link]. To evaluate model predictive performance, we estimated the power draw of
7

| Environ.Res.:Energy2(2025)045016 |     |     |     |     |     | ACNewkirketal |
| -------------------------------- | --- | --- | --- | --- | --- | ------------- |
Table1.LOOCVcoefficientstabilityandcluster-robustsignificance.
Asymptoticmodel Sigmoidmodel
| Clusterrobustnessresults |     |     | α           |     |               |             |
| ------------------------ | --- | --- | ----------- | --- | ------------- | ----------- |
|                          |     |     |             |     | k             | x0          |
| Parameterestimate        |     |     | 5.55        |     | 1.12          | 11.46       |
| Standarderror            |     |     | 1.31        |     | 0.09          | 0.68        |
| t-value                  |     |     | 4.25        |     | 3.6           | 16.66       |
| p-value                  |     |     | <2×10−16∗∗∗ |     | 2.93∗10∧–7∗∗∗ | <2×10−16∗∗∗ |
| LOOCVsummary             |     |     | α           |     | k             | x0          |
| Mean                     |     |     | 5.56        |     | 1.01          | 11.24       |
| StdDev                   |     |     | 0.43        |     | 0.4           | 0.72        |
| CoV(%)                   |     |     | 7.7         |     | 39.6          | 6.4         |
workloads and configurations not represented within our training set: a later submission to MLPerf for
LLM training by a different submitter, and a UNET medical image classifier within the SMC submission.
4.1.Modelselectionandvalidation
Given the non-linear nature of our model specifications, a direct estimation approach presented conver-
gence challenges. Attempting to simultaneously estimate all parameters across both the asymptotic and
sigmoid functional forms resulted in inconsistent convergence, a common issue in non-linear regression
with interdependent parameters. Our non-linear model specifications present parameter identification
challenges due to strong interdependence between shape parameters (α,k,x ) and magnitude paramet-
0
ers (P , P ). When estimated simultaneously, these parameters often result in multiple local optima
| idle comp |     |     |     |     |     |     |
| --------- | --- | --- | --- | --- | --- | --- |
with similar fit quality but dramatically different parameter values. This ‘ridge’ in the optimization land-
scape leads to unstable convergence and physically implausible parameter estimates.
To address this challenge, we implemented a two-stage estimation procedure: first constraining mag-
nitude parameters to physically measured values while estimating shape parameters, then using those
stabilized shape parameters to refine our final model. This approach prioritizes parameters with direct
physical interpretation while ensuring numerical stability. Our sequential fitting strategy is analogous to
profile likelihood methods, where parameters of primary interest are estimated by constructing a profile
| of the likelihood | function over | nuisance | parameters | [68]. |     |     |
| ----------------- | ------------- | -------- | ---------- | ----- | --- | --- |
We incorporated some physical constraints into our initial model based on values measured in Latif
etal (2025) for idle power and the GPU burn. The idle power for an air cool node with a rear-door heat
◦C
exchanger at 24 was measured to be a stable value of 1.8 kw. During a combined stress test of the
GPUs and CPUs on the node at their maximum utilization, the node stably drew 8.4 kW. Accordingly,
in our models we constrained the maximum power at 8.4 kw, based on the empirical measurements
from the GPU burn test. This represents an experimental proxy for the maximum possible utilization
workload. With these constraints established, we proceeded to estimate the remaining parameters: the
steepness coefficient (α) for the asymptotic model and the inflection point (x ) and steepness (k) for the
0
sigmoid model. This approach reduces dimensionality improving parameter identifiability.
| To evaluate | generalizability, | we employed | a three-part |     | validation strategy: |     |
| ----------- | ----------------- | ----------- | ------------ | --- | -------------------- | --- |
(1) Cluster robustness tests using heteroskedasticity-consistent standard errors grouped by workload
| type to | account for within-workload |     | correlation |     |     |     |
| ------- | --------------------------- | --- | ----------- | --- | --- | --- |
(2) Leave-one-out cross-validation (LOOCV) to assess steepness parameter stability across different
| architectural | paradigms | and training | configurations |     |     |     |
| ------------- | --------- | ------------ | -------------- | --- | --- | --- |
(3) Out-of-sample validation of final model specifications using out-of-sample workloads including an
independently submitted MLPerf LLM training run and a UNET medical image classifier
To validate our estimates, we performed a cluster robustness test, treating each individual work-
load as a distinct cluster. This accounts for potential correlation within similar workloads while allow-
ing independence between different architectural paradigms and configurations. The coefficient estim-
ates for our population-level steepness parameters were cluster-robust significant (P < .01) as shown in
table 1, confirming that our parameter estimates remain robust when accounting for within-workload
error correlation.
To further validate the robustness of this approach, we conducted LOOCV, systematically exclud-
ing each workload from our dataset and re-estimating the steepness parameters. This procedure assesses
how sensitive our parameter estimates are to the inclusion or exclusion of specific workloads. The full
8

Environ.Res.:Energy2(2025)045016 ACNewkirketal
LOOCV summary table showing parameter stability as individual workloads are excluded is available in
appendix D.
The LOOCV results demonstrate strong parameter stability across most workloads, with coefficients
of variation (CoV) of 7.7% for the asymptotic model’s steepness parameter and 6.4% for the sigmoid
model’s inflection point. However, we identified BNL—Resnet 1 as a potential outlier, with parameter
estimates diverging notably from the rest of the dataset, indicating a problematically high-influence
cluster within our sample.
This workload exhibited low GPU utilization: 36% on average as compared to 77%–93% in the other
BNL runs [48]. This is likely due to the small batch size causing frequent memory transfers that throttle
GPU performance [69, 70]. This creates a fundamentally different power-computation relationship than
our model aims to characterize, as the hardware is not compute-bound but memory-bound. Including
this outlier would bias our model toward a power-computation relationship not representative of the
performance-optimized configurations typical in production environments
Given the high coefficient stability across the other workloads, we excluded the BNL—Resnet 1
workload from our final parameter estimation to avoid biasing our model toward this atypical oper-
ating condition with a known experimental confound. Additionally, the SMC—Llama-70 B [8] work-
load shares identical architectural, hyperparametric, and nodal characteristics with one of our validation
workloads. To avoid data leakage, we excluded this workload from our training set, including it instead
in the validation group. After these exclusions, we recalculated the population values for steepness para-
meters to use in subsequent estimation phases: α = 5.11 for the asymptotic model and x = 9.91. Given
0
the high CoV of k, we elected to fit our sigmoid models leaving k unconstrained, and they were able to
successfully converge to physically reasonable values.
With stable steepness parameters identified through cross-validation, we proceeded to estimate three
final model specifications. We fit dataset-wide asymptotic and sigmoid models using the established
steepness parameters. Additionally, to account for architecture-specific power behaviors observed in
preliminary analysis, we developed an extended asymptotic specification incorporating fixed effects for
model architecture (transformer vs CNN). This architecture-specific model maintains the same func-
tional form but allows separate magnitude parameters for each architecture type, potentially capturing
the distinct power profiles which vary by the underlying model architecture [42].
5.Results
5.1.Workloadcharacterization
Resnet [71] models are CNN, while Llama2 [40] and GPT-3 [29] are each Transformer architecture
DNNs. All workloads sourced from Latif etal are preceded by the identifier BNL, and all other work-
loads were sourced from SMC. The BNL workloads include two configurations of Resnet, which differ
by batch size. BNL-Resnet 1 refers to the 512-image global batch workload, while BNL-Resnet 2 cor-
responds to the 4096 batch size. The SMC training runs concluded upon reaching MLPerf-specified
quality targets. For image classification, ResNet training continued until achieving 75.90% accuracy on
ImageNet. The GPT3 language model trained until reaching a log perplexity of 2.69, while Llama-70 B
is fine-tuned with the LoRA method on the SCROLLS GovReport dataset concluded at a cross entropy
loss of 0.925. A full inventory of summary statistics for each workload is shown in table 2. Boxplots of
all sampled power measurements for each workload are displayed in figure 1.
While multi-nodal training produced the highest measured per-node maximum power, the node-
level average for the most computationally dense workloads was consistent across single and multi-nodal
training. In fact, the highest average node power (7.79 kW) was observed in the single node BNL train-
ing of Llama-13 B. Note that the average and maximum power draw measured in each workload never
approached the manufacturer rated maximum of 10.2 kW.
Models of different architectures differ in their load profile. Shallow CNNs display a flat power
demand time-series, with a single, uninterrupted period of high computational intensity. This is consist-
ent with the load profile of physical simulation and other conventional HPC workloads [72]. An illus-
trative example of this load shape is the image classifier training shown in figure 2. In contrast, DNN
models display characteristic square-wave load, with periods of higher demand punctuated by troughs at
both the chip and the node level, as shown in figure 3.
The characteristic DNN waveform reflects the parallelization of the computation. During training,
each accelerator only operates on a partition of the model using a subset of the training data. While
individual GPUs can achieve high utilization during active computation, they briefly enter lower-power
states while waiting for results from other parts of the system. These troughs in power demand occur at
multiple scales. At the chip and node level, GPUs may be throttled while waiting for results from slower
9

Environ.Res.:Energy2(2025)045016
ACNewkirketal
Table2.Summarystatisticsforeachindividualworkloadinourdataset.AllsystemsuseNVIDIAH100-SXM5-80GBGPUs(8pernode).B=billionparameters,M=million.Batchreferstotheglobalbatchsize.Foreach
workload,averagepower(Pavg),maximumpower(Pmax),andstandarddeviation(SD)arereportedinkilowatts(kW).Powermeasurementsareper-node,energyvaluesrepresenttotalITsystemconsumptionincludingestimated
interconnectpower.Globalbatchsize(Batch)valuesaresourcedfromtherelevantconfigurationfiles.FLOPSaretheestimatedfloatingpointoperationsperiteration,calculatedaccordingtoequation(10)–(12),andFLOPS/nodeis
oureffectiveFLOPS-per-nodecomputationaldemandestimate.BNLindicatesBrookhavenNationalLaboratorydata,whileSMCindicatesopen-sourcebenchmarkingdatafromSustainableMetalCloud.Columnsproceed
left-to-rightfromworkloadconfigurationandidentifierstomeasuredvalues.
workload arch. param. batch(global) nodes flops flops/node pavg (kw) Pmax (Kw) sd(kw) duration(hours) itenergy(kwh)
smc-gpt3-175b[64] DNN 175B 2048 64 6.01×101⁸ 9.40×101⁶ 7.67 8.45 0.73 0.95 464.94
smc-llama-70b[64] DNN 70B 64 64 1.47×101⁷ 2.29×101⁵ 5.91 8.76 1.52 0.03 12.10
smc-llama-70b[8] DNN 70B 8 8 1.83×101⁶ 2.29×101⁵ 7.73 8.73 1.11` 0.09 5.43
smc-llama-70b[1] DNN 70B 8 1 1.83×101⁶ 1.83×101⁶ 6.78 7.32 1.05 0.5 3.39
bnl-llama-13b[1] DNN 13B 8 1 6.03×101⁸ 6.03×101⁸ 7.79 8.42 0.61 8 62.36
smc-resnet1[8] CNN 26M 3200 8 3.46×1013 4.32×1012 6.36 7.89 1.66 0.07 3.75
smc-resnet2[1] CNN 26M 3200 1 3.46×1013 3.46×1013 6.76 6.88 0.29 0.22 1.51
bnl-resnet1[1] CNN 60M 512 1 3.54×1011 3.54×1011 4.6 5.02 0.34 26.8 123.41
bnl—resnet2[1] CNN 60M 4096 1 2.83×1012 2.83×1012 5.76 6.48 0.11 5.25 30.15
10

Environ.Res.:Energy2(2025)045016 ACNewkirketal
Figure1.BoxplotsofmeasuredserverpowerdemandacrossdifferentAItrainingworkloadsfromBrookhavenNationalLab
(gold)andSustainableMetalCloud(blue)facilities.Thedashedlineindicatesmanufacturer-ratedmaximumpower(TDP)of
10.2kW.Boxesshowinterquartilerangewithmedianline;whiskersextendto1.5×IQR;pointsindicateoutliers.Notethatmeas-
uredpowerdrawconsistentlyremainswellbelowTDP,witharchitecturaldifferencesevidentbetweenthetransformermodel
(Llama,GPT3)andconvolutionalneuralnet(ResNet)workloads.
computations elsewhere in the network. System-wide drops in power draw occur during key synchron-
ization points: when partial results are checked for consistency across nodes, when parameter updates
are propagated through the system, when updated weights are written to memory, and when new train-
ing data is loaded from storage into GPU memory. Future empirical research should collect detailed
component-level sub-metered demand data during training runs to identify the composition of demand
over time.
These results demonstrate the importance of empirical validation of training power demand. At the
node level, the interactions between accelerator computational demand, memory, supervisory logic, and
interconnect mean IT power demand is not steady state within deep learning workloads. Further, previ-
ous work has found that the discrepancy between empirically measured power demand on a wattmeter
and software approximation differed according to accelerator [73, 74]. The optimization of node-power-
performance vs throughput vs system energy performance is non-trivial [75]), see appendix A for more
detail These relationships evolve as the hardware does, as clusters grow and individual racks approach
100 kW of rated IT load [53] detailed empirical understanding of these interactions should keep pace.
Component level data could enable system optimization, and detailed time resolution of power draw
data could enable better assessment of the grid impacts of these facilities.
11

Environ.Res.:Energy2(2025)045016 ACNewkirketal
Figure2.Node-levelpowerdemandduring8-nodeResNet-26Mtraining.Eachlinerepresentsauniquenodeinthetraining
cluster.Theflatpowerprofileduringthecompute-intensivephase(1–4min)ischaracteristicofCNNarchitectures.Notethe
threedistinctphases:initialization(∼2.5kW),compute-intensivetraining(∼5.8kW),andcompletion.Minimalnode-to-node
variabilitysimilartoclassicalHPCandphysicalmodelingworkloads.
6.Statisticalestimatorsandmodelperformance
Our analysis evaluated three model specifications: a basic asymptotic model, an architecture-specific
model differentiating between transformer and CNN architectures, and a sigmoid model. All models
were fitted using the two-stage estimation procedure described in the methods, with fixed steepness
parameters derived from our preliminary analysis: α = 5.11, x = 9.91, and a P value of 1.86 kW.
0 idle
Table 3 presents coefficient estimates and statistical significance for each model.
To evaluate predictive accuracy, we assessed our models using both in-sample workloads and four
out-of-sample validation workloads representing diverse configurations: two 8-node Llama-70 B imple-
mentations (from Dell and SMC) and UNet-3D medical image classifier workloads trained on either
1 or 9 nodes. This validation dataset spans both transformer and CNN architectures, includes single
and multi-node configurations, and incorporates data from multiple sources, providing a robust test
of model generalizability. For each workload, we compared estimated energy consumption (based on
modeled power and average node duration) to empirically measured energy use to calculate MAPE. A
full table of summary statistics for the validation workloads is available in appendix D.
While the sigmoid model achieved the best in-sample fit (MAPE = 9.34%), the architecture-specific
asymptotic model demonstrated superior generalization to unseen workloads (MAPE = 5.39%). This
suggests that accounting for architectural differences in power consumption patterns can improve work-
load power prediction. The superior out-of-sample performance of both the sigmoid and architecture-
specific models compared to in-sample accuracy likely reflects the validation datasets’ closer align-
ment to compute-optimal configurations. Overall, coefficients were stable across different specifications,
with estimates differing by less than cluster robust standard errors. Note the comparatively large stand-
ard error in sigmoid active power estimate, and the lack of cluster-robust significance in the steepness
estimate.
To assess model robustness, we conducted LOOCV, systematically excluding each workload and re-
estimating model parameters. Table 4 summarizes the stability metrics across all models.
12

Environ.Res.:Energy2(2025)045016 ACNewkirketal
Figure3.Timeseriesofnode-levelpowerdemandduringLlama-70Btrainingacross8nodesatSustainableMetalCloud.Each
linerepresentsauniquenode.Thecharacteristicsquare-wavepatternoftransformerarchitecturetrainingisevident,withregular
dropsinpowerdemandacrossallnodes(e.g.at2:20)correspondingtosynchronizationpointsandmemoryaccessperiods.Power
dropsofindividualnodesduringcomputeintensivephaseslikelycorrespondtothrottlingasGPUsornodesawaitintermediate
valuesfromotherprocessors.
All asymptotic model variants demonstrated excellent parameter stability with CoV below 3.2%,
indicating robust estimation regardless of which workload was excluded. The architecture-specific para-
meters maintained tight ranges despite architectural diversity in our dataset, with LLM compute power
(β ) consistently higher than CNN power (β ) across all LOOCV iterations. The sig-
Comp_LLM CompCNN
moid model showed acceptable stability for P (CoV = 8.59%) but poor stability for the trans-
max
ition steepness parameter k (CoV = 42.14%), confirming parameter identification challenges in this
specification.
Based on our analysis of cluster-robustness, predictive validity, and parameter stability, we selected
the architecture-specific asymptotic model as our preferred specification. This model balances excel-
lent parameter stability (CoV < 3.2%) with superior out-of-sample prediction accuracy (5.39% MAPE),
while capturing power consumption differences between transformer and CNN architectures. The basic
asymptotic model offers slightly better parameter stability but sacrifices prediction accuracy and fails to
capture architectural differences in power behavior. The sigmoid model, despite strong predictive per-
formance, suffers from parameter instability and identification issues, and a lack of cluster-robust sig-
nificance in the steepness parameter, that limit its practical utility. The sigmoid model may better cap-
ture power behavior at very low compute intensities where theory suggests it better represents gradual
resource activation, while both specifications perform similarly at high utilization. For intermediate util-
ization regimes, and when comparing workloads with different architectures, the architecture-specific
asymptotic model provides superior predictive accuracy.
In terms of the performance of the statistical estimator, our goal was to better predict the total
energy use of these workloads using this estimate of average node power demand while training. To eval-
uate this, we compare our empirically measured energy use for each workload to an estimate based on
training duration and an approximation of node power. These approximations include our architec-
ture fixed-effect model prediction, the TDP of the GPU as a lower bound (GPU-Hours X GPU TDP),
and the TDP of the Node as an upper bound. The percentage errors of these three estimates of node
power draw across our in-sample data are as follows: δ = 36.83%, δ = 27.26%, δ = 11.46%.
node chip model
13

Environ.Res.:Energy2(2025)045016
Table3.Robustweightedregressionestimatesofactivepowercoefficientsestimates,statisticalsignificance,andpredictionaccuracyforthreemodelspecifications.TheAsymptoticmodelusesasinglepowersaturationparameter,
whiletheArchitecture-SpecificmodelemploysseparateparametersforLLMandCNNworkloads.TheSigmoidmodelimplementsadifferentfunctionalformwithtransitionsteepnessparameterk.Allmodelswerevalidated
againstfourout-of-sampleworkloads.Allsignificanceandstandarderrorsarethecluster-robustvalues.Starsdenotesignificancecodes,MAPEvaluesshowin-sampleerrorfollowedbyout-of-sampleerrorinparenthesesand
demarcatedbyadagger.Notetheparameterkisdimensionlessandisdisplayedwiththeothersforconvenience.
14
Model COEF. Estimate(kW) STD.Error(kW) T-Value P-Value EnergyMape(%)
AsymptoticYˆ=P +β log ( x ) β 6.65 (.35) 19.04 <0.001∗∗∗ 11.8(7.6†)
|     | idle | compα+ lo g ( x) | comp |     |     |     |     |     |
| --- | ---- | ---------------- | ---- | --- | --- | --- | --- | --- |
Architecture-fixedeffect β 6.89 (.50) 13.65 <0.001∗∗∗ 11.1(5.4†)
compLLM
| Yˆ=P    | log(x)       |     |     |     |     |     |     |     |
| ------- | ------------ | --- | --- | --- | --- | --- | --- | --- |
| idle +β | archα+log(x) |     |     |     |     |     |     |     |
<0.001∗∗∗
| whereβ     | dependsonmodelarchitecture |                 | β       | 6.28 | (.32)  | 19.46 |           |           |
| ---------- | -------------------------- | --------------- | ------- | ---- | ------ | ----- | --------- | --------- |
| arch       |                            |                 | compCNN |      |        |       |           |           |
|            |                            | e( x − x0 ) / k |         |      |        |       | <0.001∗∗∗ |           |
| SigmoidY=P | +β                         |                 | β       | 6.94 | (1.33) | 5.23  |           |           |
|            | idle comp1+                | e ( x− x 0 ) /k | comp    |      |        |       |           | 9.3(5.5†) |
|            |                            |                 | k       | 0.19 | (.16)  | 1.19  | .235      |           |
ACNewkirketal

Environ.Res.:Energy2(2025)045016 ACNewkirketal
Table4.Parameterstabilityanalysisacrossmodelspecifications,showingmeans,coefficientsofvariation(CoV),andrangeswhen
systematicallyexcludingeachworkload.LowerCoVvaluesindicategreaterparameterstability.
Model Parameter mean(kw) cov(%) range(kw)
Asymptotic B 6.6 2.0 6.4–6.8
Comp
architecture-specific β 6.9 3.2 6.6–7.3
CompLLM
B 6.3 2.5 6.0–6.6
CompCNN
Sigmoid B 6.7 8.6 5.4–7.6
Comp
k 0.23 42.1 0.14–0.46
Figure4.Comparisonofworkloadenergyuseestimatesnormalizedtoempiricalmeasurements(100%).Dottedbarsspanthe
rangebetweenchipTDP-based(lowerbound)andnodeTDP-based(upperbound)estimates.Soliddotsindicateempiric-
allymeasuredenergyconsumption,coloraccordingtothedatasource,blackXmarkersindicatemodel-predictedvalues.In-
trainingsampleworkloadsareontheleftoftheplot,whileout-of-sampleworkloadsareontherightoftheplot.Theproposed
architecture-fixed-effectmodelenergyestimates(meanabsolutepercenterror11.05%insample,5.39%outofsample)outper-
formsbothTDP-basedapproaches(chipTDPMAPE21.82%,nodeMAPEerror42.41%)acrossevaluatedworkloads.Out-of-
sampleperformancelikelyreflectsworkloadswithhighercomputationalsaturation.
In terms of practical utility, estimating workload energy use provides the most value. We evaluated each
model’s predictive performance using MAPE for both in-sample and out-of-sample predictions. Plots
of the architecture-fixed-effect estimates of total energy use of both in-sample and out-of-sample work-
loads, normalized to the empirical measurements for each workload are shown below in figure 4.
7.Limitations
A main limitation to this research is the availability of empirical data for emerging hardware configura-
tions. Next-generation GPU architectures (e.g. Blackwell B200) and newer rack-scale configurations such
as NVIDIA’s 72-GPU pods may exhibit different thermal and power distribution characteristics com-
pared to the 8-GPU nodes we studied. With respect to cluster scale, our dataset spans 1–64 nodes and
we observe node-level power maxima consistent across node quantities. Commercial AI training clusters
comprising tens of thousands of GPUS, unless they are in emerging configurations like rack scale pods,
are composed of nodes architecturally similar to those we measured. If large-cluster networking overhead
introduces non-linear GPU throttling, then we would predict clusters capable of training larger mod-
els with fleets of more GPUs, but at lower chip and node level utilization than we observe in our data.
Facility data is necessary to confirm generalization of these results or to characterize distinct behaviors at
larger cluster scale.
15

Environ.Res.:Energy2(2025)045016 ACNewkirketal
Commercial operators face strong economic incentives to maximize hardware utilization, suggesting
that production workloads should similarly saturate available computational resources. Unless network
communication overhead scales in ways not captured by our multi-node measurements, our observed
per-node power behavior should generalize to larger deployments. The 8-GPU server configuration
remains the dominant unit of deployment for the time being and thus represents our most appropriate
unit of analysis until empirical data from alternative configurations become available. Extension of these
results through larger datasets incorporating more diverse workloads, emerging hardware configurations,
and varied operational conditions represents an important avenue for future research.
Prior work has identified systematic discrepancies between GPU-embedded sensor readings and
externally validated power measurements using calibrated instrumentation [73, 76]. While facility-level
power monitoring through DCIM software and PDU metering typically provides more reliable data than
onboard sensors [67], the temporal resolution and component-level granularity of these measurements
could be improved through more sophisticated metering.
The interaction between IT load and cooling infrastructure represents another limitation. We priorit-
ized estimating IT load as in energy-systems modeling, infrastructure and facility energy-use are typically
extrapolated from this parameter. However, IT load and infrastructure are not fully independent, espe-
cially in compute-dense applications [77]. H100 GPUs operate with dynamic-voltage-frequency-scaling
(DVFS), where voltage and clockspeed are adjusted to optimize energy or throughput based on work-
load characteristics and chip temperature [78]. This creates a bidirectional relationship between cooling
efficiency and computational performance: more effective cooling enables higher operating frequencies
and more energy-efficient transistor operation [79]. DVFS techniques can dramatically improve energy
performance [80], with inference representing a particularly promising application [81, 82].
Direct-to-chip liquid cooling [83–86] or immersion cooling [87] could enable different power-
performance tradeoffs by maintaining lower junction temperatures. This would allow GPUs to sustain
higher clock frequencies without thermal throttling, potentially resulting in higher instantaneous power
draw but shorter training times and potentially improved overall energy efficiency. Future work should
systematically evaluate the impact of cooling technology on node-level power profiles across identical
workloads, ideally using controlled experiments with the same computational hardware under differ-
ent cooling regimes. Including direct measurements of cooling system energy consumption would sup-
port more accurate total facility energy projections and inform cooling technology selection for new
AI training facilities, and would enable better characterization of the cooling technology impact on IT
performance [88].
Additionally, the operational intensity of a given model (required FLOPS per parameter) is known to
vary according to architectural choices. More sophisticated model specifications based on detailed rela-
tionships between hyperparameter choice, architectural characteristics, and workload configuration may
enable more accurate prediction, conditional on their ability to generalize across workloads. The lack of
component-level submetered power data also limits our ability to precisely attribute power draw to spe-
cific elements of the system during different phases of training. These limitations should be considered
when assessing the implications of this work.
8.Discussion
To illustrate the importance of accurate power measurement, consider a hypothetical training cluster
in Iowa containing 20 000 H100 GPUs across 2500 nodes—a scale consistent with current commercial
clusters [89]. Consider all 2500 nodes to be training foundation model for 90 d, an approximate training
duration of current commercial models. Assume the cluster has a PUE of 1.1, the value Alphabet repor-
ted for their facilities in 2023 [90], and ten percent facility power conversion and switching losses.
Our architecture fixed-effect asymptotic model predicts each node draws 7.3 kW. Over the 90 d
training period, we estimate this cluster would consume approximately 49.0 GWh of electricity. Using
Iowa’s regional grid carbon intensity of 428 kg CO2e per MWh [91], this training run would then emit
20 970 tons of CO2e. However, if we had instead relied on the manufacturer-rated TDP of 10.2 kW
per node, as many facility planners do, our estimate of total energy consumed would be 68 GWh. This
19 GWh difference in estimates represents approximately 8132 tons of CO2e—equivalent to the annual
emissions of 1900 passenger vehicles.
The carbon intensity value itself introduces considerable uncertainty. Using the EPA’s non-baseload
value of 806 kg CO2e per MWh rather than the average produces estimates differing by 15 300 tons
CO2e. This demonstrates why accurate power measurement proves critical for both infrastructure plan-
ning and environmental impact assessment, as measurement uncertainty compounds across impact
estimates. While this hypothetical facility’s absolute energy and carbon footprint remains significant
16

Environ.Res.:Energy2(2025)045016 ACNewkirketal
regardless of the calculation method, effective planning and optimization demands precise operational
understanding.
Uncertainty in the IT load for AI training facilities is not merely a theoretical concern; it creates tan-
gible challenges for infrastructure providers responsible for electrical grid stability and capacity planning.
The lack of transparency around actual power demand in the data center sector has historically resulted
in numerous inaccurate claims and projections of energy consumption [92]. Empirical data to under-
stand IT power demand under actual operating conditions was highlighted in a recent report to U.S.
Congress [93].
In our conversations with electrical utilities and energy infrastructure planners, uncertainty in l IT
demand was a consistent pain point. As one grid infrastructure planner candidly expressed: ‘The most
significant headache in working with [AI training facilities] is that I do not know how much [electri-
city] their IT will actually consume. When a facility claims it is 100 MW [rated IT load], how much
demand is that really?’12 This ambiguity compounds through multiple sources of uncertainty: the gap
between rated and actual hardware power consumption, facility-specific cooling configurations (which
can vary from traditional air cooling to more efficient direct-to-chip liquid solutions), and phased
deployment schedules that may spread capital expenditures across years. Infrastructure planners must
determine whether a facility marketed as ‘100 MW of IT load’ represents fully deployed capacity or
includes planned expansions financed by initial operations. These uncertainties directly impact critical
planning decisions: transformer and substation capacity requirements, transmission infrastructure sizing,
and even generation resource adequacy assessments.
The rapid expansion of AI infrastructure need not jeopardize energy system reliability or the clean
energy transition, but it requires both greater transparency in facility planning and careful management
of actual operational demand profiles. The sheer scale of the workload means that operators are well
incentivized towards efficiency [94]. Additionally, the up-front capital requirement and small supply
of AI training hardware have resulted in a concentration of capabilities in the largest scale data center
operators [92], service providers with demonstrated industry leading efficiency performance [94–96],
though the emergence of AI native small-cloud providers may complicate this characterization.
The heat density of specialized AI training chips makes them ideal matches for the highest effi-
ciency, liquid cooling systems [97], both direct-to-chip and immersion. Recognizing this reality, in 2023
Meta fundamentally redesigned their AI data center for liquid cooling infrastructure [98]. The dura-
tion of large-scale training runs means that AI training has low latency sensitivity [31]. This is not to
say that individual elements of the AI training hardware stack are latency tolerant between one another,
rather that the duration of training runs makes them insensitive to location derived network delays. This
robustness combined with the post-training processing models go through means that these facilities
have high degrees of freedom in site selection. As the bulk of data center environmental impact is site
dependent [23], AI training centers are free to locate where the power is green and inexpensive, can be
carbon-aware scheduled [31], and are strong candidates for demand response [99].
The relationship between cooling technology and energy efficiency requires some detailed consid-
eration. While liquid cooling enables higher GPU operating frequencies and voltages, this can result in
non-linear increases in power consumption due to the voltage-frequency characteristics of semiconductor
devices. At the node level, liquid cooling may reduce energy consumption by replacing inefficient air-
cooling fans, but the net effect on system energy use is complex. Users may leverage the increased com-
putational throughput enabled by liquid cooling to run more intensive workloads, potentially creating a
rebound effect in energy consumption. Alternatively, while liquid cooling might enable operating states
with worse instantaneous energy efficiency (in terms of operations per watt), the associated performance
improvements could reduce total training time and improve lifecycle energy use. Understanding these
tradeoffs requires detailed empirical measurement, at the chip, node, cluster, and facility level.
Previous work projecting large growth in data center energy use did not adequately account for the
improvements in data center energy efficiency, which enabled global internet traffic to grow by 550%
from 2018, while data center energy use only went up 6% [94]. However, AI compute is fundamentally
different from traditional HPC, and counting on data center efficiency to blunt the growth of AI energy
use is not a robust strategy. The stakes for accurate forecasting are high—future data center electricity
projections inform stakeholders on needed development for electricity generation and transmission to
allow for strategic growth that benefits the environment and broader economy [100]. Overestimating
future electricity demand may lead to development of electricity infrastructure unable to recoup costs,
while underestimates can impede AI technology progress.
12Personalcommunication,Virginiaelectricalutilityemployee,April2025.
17

Environ.Res.:Energy2(2025)045016 ACNewkirketal
The rapid power fluctuations observed during training workloads at the node level, results consist-
ent with findings at the chip level [33], could stress the grid, requiring fast-ramping and grid-forming
resources to ensure service stability [101]. These workload timeseries suggest that an 80 000 chip cluster
would have in-training demand swings of approximately 24 MW in the space of 20 ms. Swings of such
scale and speed are known to cause issues for local electric grids at HPC centers [102]. How problem-
atic these transients will be to electrical infrastructure depends on their frequency and ramp rate, precise
characterization of which requires sampling at greater resolution than our dataset or integrated GPU
sensors [103]. These data would enable data center users to optimize and smooth power demands and
grid operators to manage anticipated loads [104].
While reporting total energy use to train a given model is vital for assessing efficiency and hardware
utilization, it is insufficient to characterize the strains these workloads place on electrical infrastructure.
The temporal power demand characteristics, particularly high frequency demand fluctuation observed
in transformer architecture training, create significant operational challenges [105]. As models grow in
parameter count and training duration, and as training potentially becomes distributed across facilit-
ies, understanding these load profiles becomes critical for infrastructure planning and operation. High-
resolution time series power measurements would enable several key optimizations: identification of syn-
chronization bottlenecks, evaluation of different parallelization strategies, and opportunities for power-
aware scheduling [106]. Additionally, detailed power data could inform the co-design of algorithms and
hardware to better manage these distinctive load patterns, potentially enabling more efficient facility
operation without sacrificing training or model performance. Long-run management will require a com-
bination of GPU-level hardware interventions, software optimization, responsive facility energy storage
[103], and grid side demand and frequency response efforts [104]. Even when large-scale outages are
avoided, these rapid power fluctuations degrade local power quality through voltage sags and harmonic
distortion, disrupting sensitive equipment at nearby hospitals, co-located data centers, and residential
areas that share distribution infrastructure with training cluster.
9.SourcesofuncertaintyinAIenergyusemodeling
These results suggest several lines of research on AI related energy use. One is continued empirical
effort to comprehensively characterize the energy performance of hardware running AI workloads.
Benchmarking the energy performance of training across different cooling technologies is one such
approach. Alternatively, detailed component-level submetering would provide more granular understand-
ing of subsystem utilization and could potentially enable workload optimization. As hardware and facil-
ities evolve, empirical work must keep pace. Future analyses or benchmarks of training energy should
include node or cluster level power demand time series and GPU utilization [92]. While more technic-
ally challenging [107], component sub-metering would provide greater still greater insight.
Future hardware generations may exhibit fundamentally different component power distributions
within the server bundle. The transition from air-cooled to liquid-cooled GPU configurations, for
instance, would dramatically reduce or eliminate the behind-the-meter fan power we measure (see
appendix C), shifting the shape of the power-performance curve in ways our current model cannot pre-
dict. Another critical source of uncertainty in projecting facility-level energy consumption is the capacity
factor for training hardware (the fraction of time training hardware operates at high utilization). While
the high capital costs of AI accelerators create strong economic incentives for continuous operation,
actual scheduling involves maintenance windows, workload transitions, debugging periods, and vary-
ing job sizes that prevent sustained peak utilization. Production job composition for a modeled cluster is
likely mixed in terms of computational intensity, and there is some friction in scheduling, implementa-
tion, and dispatch. Each would reduce the energy footprint of a given cluster compared to a theoretical
maximum.
ML research should expand to more systematically characterize the energy implications of architec-
tural choices. The energy performance impacts of hyperparameter choice, multi-facility training, and
parallelization across the 10 000 GPU clusters remain unclear. Understanding these relationships could
inform model development—complementing the traditional metrics of accuracy and training time with
energy performance. Energy systems research should develop more granular understanding of these facil-
ities’ load profiles and grid impacts, grounded in empirical power draw data. More detailed characteriz-
ation of load variability and ramp rates would enable both better infrastructure planning and potential
optimization opportunities. Every time a benchmark is run, energy and power should also be measured.
The nature and scale of demand for inference is a major source of uncertainty in long-term
models of AI energy use, with a more detailed discussion available in appendix B. There are signific-
ant economic factors which underly scholarly projections of future inference energy use. One is the
18

Environ.Res.:Energy2(2025)045016 ACNewkirketal
rate of consumer adoption of AI related products beginning in 2023; by some measures ChatGPT had
the fastest rate of consumer adoption in software history [108]. Additionally, the training cost struc-
ture encourages expansive deployment of AI models. Recall that training is performed in discrete gen-
erational batches, typically on a hardware stack dominated by upfront capital costs [109]. This training
cost structure means that firms have a strong incentive to deploy trained models as widely as possible,
to better amortize the upfront training cost. Inference costs will be passed through to the user, either
directly through subscription fees or indirectly through monetization of inference related web traffic.
Thus, while firms will seek to recoup model training costs through broad deployment and long-term
use, inference queries will be driven by end user value perception. These structural factors give us direc-
tional insight into inference computational share, but scale remains an open question, as it will be driven
by user demand.
Models of future inference energy consumption face interacting uncertainties: hardware performance,
hardware composition, algorithmic efficiency, demand profile, and facility characteristics. The effective
energy performance of the inferencing hardware stack is in part determined by composition, what chips
are doing the inferencing. The representative facility and cooling system for inference will depend on
this hardware stack, as well as the latency sensitivity of the workload. Demand for inference will inform
both the total scale of the workload, and the latency sensitivity of this demand. Accurately predicting
any of these characteristics in isolation is daunting, assessing all four as they mutually interact presents
a profound challenge. Future work on modeling the energy footprint of inference should explicitly state
the assumptions of these characteristics for each scenario, to ensure a clear understanding by researchers
of the respective sensitivity.
10.Conclusion
Our empirical analysis demonstrates that AI training hardware operates well below manufacturer-rated
power limits, with even computationally intensive workloads drawing no more than 76% of rated TDP.
Through development of a novel statistical model relating computational intensity to node-level power
demand, we achieved significantly improved accuracy in predicting training energy consumption com-
pared to conventional TDP-based approaches. This more precise understanding of actual power dynam-
ics enables better infrastructure planning and optimization while highlighting important differences
between CNN and transformer architecture power signatures that must be considered in facility design.
The rapid evolution of AI capabilities and corresponding growth in computational demands makes
accurate power measurement and modeling—and managing uncertainty—increasingly critical. Our
findings that AI training workloads exhibit substantial power fluctuations, particularly in transformer
architectures, suggests these facilities may place novel demands on electrical infrastructure. While the
industry’s economic incentives for efficiency and flexibility in facility siting provide some environmental
advantages, the seemingly inelastic demand for AI compute could quickly erode efficiency gains. This
underscores the importance of high-resolution empirical data collection and transparency from operators
to enable both facility optimization and effective grid integration.
These results point to several key priorities for future research: detailed component-level power
measurement to better understand subsystem interactions, systematic investigation of energy implications
across model architectures and scales, and development of more sophisticated inference energy models
that can account for heterogeneous hardware configurations and varying latency requirements. As AI
compute demands continue to grow, such empirically-grounded understanding will be essential for man-
aging energy system impacts while ensuring reliable infrastructure operation.
Dataavailabilitystatement
The data that support the findings of this study are openly available at the following URL/DOI: https://
doi.org/10.1184/R1/29067572.v1 [110].
Acknowledgment
This manuscript has been authored by an employee of the Lawrence Berkeley National Laboratory under
Contract No. DE-AC02-05CH11231 with the U.S. Department of Energy for the Industrial Efficiency
and Decarbonization Office (IEDO). The U.S. Government retains, and the publisher, by accepting the
article for publication, acknowledges, that the U.S. Government retains a non-exclusive, paid-up, irrevoc-
able, world-wide license to publish or reproduce the published form of this manuscript, or allow others
19

Environ.Res.:Energy2(2025)045016 ACNewkirketal
to do so, for U.S. Government purposes. Thank you to Sarah Smith, Alex Hubbard, Nichole Hanus, Dale
Sartor, and Sylvia Downing.
Conflictofinterest
The authors declare no competing interests.
DeclarationofgenerativeAIandAI-assistedtechnologiesinthewritingprocess
During the preparation of this work, the author(s) used Claude to improve language, clarity, and type-
setting. After using this tool or service, the author(s) reviewed and edited the content as needed and
take(s) full responsibility for the content of the publication.
Authorcontributions
Alex C Newkirk  0000-0002-6213-6865
Conceptualization (equal), Formal analysis (equal), Methodology (equal), Visualization (equal), Writing
– original draft (equal), Writing – review & editing (equal)
Jared Fernandez
Conceptualization (equal), Methodology (equal), Writing – original draft (equal), Writing – review &
editing (equal)
Jonathan Koomey
Conceptualization (equal), Writing – original draft (equal), Writing – review & editing (equal)
Imran Latif
Investigation (equal)
Emma Strubell
Conceptualization (equal), Resources (equal), Writing – review & editing (equal)
Arman Shehabi  0000-0002-1735-6973
Funding acquisition (equal), Writing – review & editing (equal)
Constantine Samaras  0000-0002-8803-2845
Conceptualization (equal), Supervision (equal), Writing – original draft (equal), Writing – review &
editing (equal)
AppendixA.AItraining:IThardwareandfacilityoverview
AI applications possess unique attributes that place novel demands on hardware infrastructure compared
to previous enterprise computing workloads. State-of-the-art deep learning systems are highly parallel-
ized, benefit tremendously from scale, and require specialized IT hardware. AI chips include graphical
processing units (GPUs), field programmable gate arrays (FPGAs), tensor processing units, and some
application-specific-integrated-circuits (ASICs) specifically designed for AI workloads. In computer hard-
ware there is a typical trade-off between generality and efficiency/speed; AI applications accentuate these
tradeoffs due to the quantity of required operations. AI accelerators perform multiple computations in
parallel, and conduct calculations at reduced precision without sacrificing output accuracy [8].
The most general-purpose computer hardware is the central processing unit (CPU), the workhorse of
conventional enterprise computer infrastructure. While theoretically capable of the repeated predictable
computations required to train and inference AI models, CPUs are at a profound performance disad-
vantage. Compared to CPUs, AI accelerators are ∼10x–1000x faster and more energy efficient in both
training and inferencing applications [8]. These performance gains are so acute that training cutting-
edge models relies on the most advanced hardware. Improvements in algorithmic efficiency, computa-
tional hardware, and system optimization have enabled higher parameter count and inference accuracy
rather than energy performance [46]. Early configurations of AI training hardware were as humble as a
single accelerator, by late 2024 the largest clusters contained tens of thousands of individual GPUs [89].
20

Environ.Res.:Energy2(2025)045016 ACNewkirketal
The most common type of AI processor is the GPU, which were originally developed to process
computer graphics13. In the early 2010s, machine learning researchers found that they could train mod-
els faster on GPU integrated hardware [111], and by 2017 GPUs were the hardware architecture in the
majority of machine learning applications [112]. GPUs are predominantly used for AI training; they
are deployed to a lesser extent for inferencing. While capable of performing robust parallel computa-
tion, GPUs are general purpose devices suitable for a variety of applications. TPUs are a related type of
processor designed by Google for their internal AI and ML applications. Though technically an ASIC,
TPUs are closest in architecture and performance to a machine-learning optimized GPU. Like GPUs,
TPUs are best suited to training workloads, though the hardware is sometimes shifted to inferencing
when it would otherwise be idle or during peak inference demand [113]. The most popular and highest
performance GPUs for AI training are designed by Nvidia, manufactured by Taiwan Semiconductor
Manufacturing Company, such as the H100 or B200. For the purposes of our energy use model, we
selected Nvidia H100 GPUs as the representative AI training chip, owing to their dominant market share
at time of writing. Note the extreme up-front capital cost to building out dedicated AI training infra-
structure with these devices, which cost on the of ∼$40 000 per GPU the year of their release [114].
To optimize model performance, training will iteratively pass data backwards and forwards through
neural layers, adjusting weighting according to an optimization function. Additionally, individual calcu-
lations will often require input from long-range dependencies or another output, and will thus require
interfacing with other neurons, layers, or values stored in memory. In practice this means that during
training, an individual parameter, batch, chip, or even rack can be throttled by memory, networking, or
just a slower computation elsewhere in the network. Training optimization then batches data and com-
putations to minimize this throttling.
We can build out a description of AI training facilities based on these characteristics. The compu-
tation will take place on specialized, accelerated processors optimized for parallel operations and back
propagation. As any individual computation often requires input data from another computation or
memory, these processors rely on large amounts of memory and high-bandwidth interconnect [115].
To avoid significant throttling, these processors should ideally be in close physical proximity. The con-
tinued performance improvement with increased computational load [28, 29, 116] means these will be
some of the largest compute scale facilities in the industry. The energy performance of a given train-
ing workload is highly sensitive to choice of accelerator. Wang etal empirically measured the energy use
to train and fine tune the AI model BERT across two different 4-GPU nodes: one with A100s, and one
with RTX 8000s [73]. This is a notable comparison as both nodes have the same manufacturer rated
TDP of 1500 W, but while the A100 is optimized for AI workloads, the RTX is a more general purpose
chip appropriate for a variety of parallel applications such as graphical rendering. Architectural optim-
ization in the A100 resulted in dramatic efficiency gains: training BERT on the A100 Node consumed
146 kWh, while the RTX based node required 368 kWh.
In comparisons between fixed workloads with constant global batch sizes in our data (i.e., LLama-
70 B 1 vs 8, and Resnet 1 vs 8), we find that increasing the allocation of computing devices (nodes)
increases the total IT energy of the workload—increasing by 60.17% and 148.34% for the LLama-70 B
and ResNet training jobs, respectively. Although more devices increases the speed at which a workload is
executed, per-node power draw does not decrease enough to offset the energy cost of additional devices.
Practitioners therefore face a three-way tradeoff between training speed, energy consumption, and infra-
structure costs that should inform their hardware provisioning decisions [70].
AppendixB.Inferenceenergyestimation
In contrast with training, inference energy consumption has only recently garnered significant scholarly
attention [26]. A review of 98 papers modeling AI energy use between 2015 and 2022 found only 17
specifically modeled a distinct inferencing energy footprint [117], though inference computational effi-
ciency has long been a topic of interest among ML researchers. Training has a distinct hardware profile
and discrete periods of operation, making it conceptually straightforward14 to estimate energy footprint
13Notethatgraphicalprocessing,physicalsimulations,andmachinelearningarecomputationallysimilar.Thisisnotcoincidence;
graphicalprocessingcanbeconceptualizedasahighlysimplifiedphysicalmodelofmaterials,fluids,andopticalbehavior.
14Notethatcloudserviceprovidersvaryinthelevelofhardwaretransparencytheyaffordusers,andcloudoperatorshavelim-
itedvisibilityintothealgorithmsbeingrunontheirsystems.Thisinformationalsiloinglimitsopportunityforhardware-software
cooptimization.
21

Environ.Res.:Energy2(2025)045016 ACNewkirketal
FigureA1.Averagenode-levelpowerdrawduringBERTmodeltrainingandfine-tuningworkloadsacrossdifferent4-GPUnode
configurations(NVIDIAA100vsRTX8000).Thedashedlineindicatesmanufacturer-ratednodeTDP(1500W).Fine-tuning
tasksincludenaturallanguageinference,questionanswering,sentimentanalysis,andnamedentityrecognition.Despiteidentical
TDPratings(dashedline,1500W),theAI-optimizedA100achieveshighercomputationalthroughputatloweraveragepower
drawforthemostcomputationallyintensiveworkload(pretraining).TheefficiencyadvantageofspecializedAIhardwareispar-
ticularlyevidentinthepretrainingphase.NotethatthedurationofA100pretrainingwas202minascomparedto357forthe
RTXbasednode,resultinginsignificantlyreducedpretrainingenergyuse.DatasourcedfromWangetal[73].
[45]. In contrast, inference is a much less distinct load, with more ambiguous hardware. Historic estim-
ates of the inferencing share of ML related energy use for a given AI model deployments range from
35% [35] to 60% [34].
Note that these comparisons of training and inference energy are for historical data before wide-
spread consumer adoption of LLMs. While inference of ML models has been a source of revenue for a
decade, these algorithmic ad-targeting and content-recommendation workloads were comparatively mod-
est and computationally streamlined compared to frontier models. Forward looking analysis projects an
increasing inference energy share as models become more capable. Median case projection by Schneider
Electric estimated inference to draw an 85% share of AI related compute load by 2028 [118].
A major challenge in modeling inference energy use is the heterogeneity of inference hardware.
Depending on the output and DNN architecture, ASICs [119], FPGAs [120], GPUs [121], or even CPUs
[26, 122] can achieve the highest performance. This then makes modeling of widespread inferencing a
challenge, as outside the laboratory inference occurs on a mixed hardware stack. Some research adopts
a top-down approach, assuming a given hardware mix, and multiplying number of inference tokens by
an efficiency derived from TDP [121] or parameterizing an inference power draw to a fraction of TDP
22

Environ.Res.:Energy2(2025)045016 ACNewkirketal
[93, 99]. Modeling LLM inference demand to match search engine request rate, Chien and coauthors
estimated inference energy use to be 1386 times the training cost of GPT-3 [99].
Empirical measurements of hardware power draw are more common in the inference related research
than in training [24, 26, 123]. This in part stems from differences in the upfront capital cost of infer-
encing hardware infrastructure as compared to training. While an individual training node costs on the
order of hundreds of thousands of U.S. dollars, inference can be performed in a laboratory setting on
commercially available hardware. Luccioni, Jernite, and Strubell used empirical inference performance to
estimate the required total queries to match training energy use of differently sized models [24]. They
estimated query totals on the order of hundreds of millions to match training costs, with widespread
consumer adoption such query totals would occur in a few months. Energy performance of inferen-
cing can also be improved through architectural and algorithmic optimization [27], and carbon aware
scheduling [99]. The inference application modeled by Chien and coauthors is consumer facing gener-
ating text, a distinctive workload with a unique latency sensitivity. Anecdotal reports of LLM chatbot
product development reference introducing additional delay in response display to better match con-
sumer preferences. Other inference loads such as robotics, algorithmic finance, or vehicle automation
may be more latency sensitive and thus possess different load shifting feasibility.
AppendixC.Alternativemodelspecificationsandcomponentpowerbehavior
While our chosen model specification maps well onto our quantity of concern, there may be superior
alternatives for physically describing the underlying computational system. One such alternative would
be a more robust decomposition of the component contributions to node and system power draw to the
component level. These cannot be determined from node level data, but we present our hypotheses for
the functional forms relating power draw of each to computational demand below:
• Logic components (G, L): Logic component power consumption follows an asymptotic relationship
due to architectural limits in parallelization and fundamental voltage-frequency constraints. At low
utilization, power consumption scales roughly linearly with frequency while voltage remains at min-
imum operational levels, reflecting the sum of constant leakage power and dynamic switching losses.
However, as computational demands increase beyond what can be achieved at minimum voltage,
higher operating frequencies require increased supply voltages, leading to cubic scaling in power con-
sumption due to the combined effect on both switching and leakage losses. This creates a distinct
inflection point in the power-performance curve where the scaling behavior transitions from linear to
cubic. GPUs display particularly complex behavior, showing non-linear decreases in power consump-
tion with reduction in arithmetic intensity, suggesting an exotic functional form [51].
• Fans (F): A bank of n single speed fans draws power according to stepwise scaling with total heat gen-
eration until all n fans are in use, which represents a ceiling of power demand. Alternatively, if each
fan is spun by a driven motor capable of variable speed operation, there will be a more complicated
scaling as each individual fan draws power depending on the cube of its speed [124, 125]. Fan con-
trollers could then optimize the energy performance of the fan bank depending on the scale and dis-
tribution of the thermal load. Precisely characterizing these dependencies, and the energy performance
impact from fully shifting thermal management of AI training servers to more efficient technologies, is
an opportunity for future empirical work.
• Memory and storage systems (S): High-bandwidth memory power demand increases step-wise linear
as memory banks are activated, up to maximum capacity. Storage drive energy use during batch load-
ing and unloading should linearly scale with model size up to a maximum. Standalone metering of
the power draw of integrated memory components (as opposed to storage) is an open technical prob-
lem, and research should prioritize a non-invasive solution which could generalize across hardware
configurations.
• Interconnect (I): power consumption likely follows a piecewise linear relationship with data movement
demands, characterized by distinct behaviors at different scales. Within nodes, high-speed GPU-to-
GPU links (like NVLink) should show approximately linear power scaling with bandwidth utilization
until hitting physical channel limits. For multi-node training, the relationship becomes more complex
as power consumption depends on both bandwidth utilization and network topology. For multi-node
training, both intra-node (between GPUs) and inter-node communication should be metered to better
capture total system energy use.
23

Environ.Res.:Energy2(2025)045016
ACNewkirketal
AppendixD.LOOCVcoefficient,workloadhyperparameter,andvalidationsetsummarytables
TableD1.FLOPcalculationsummarybyworkload.
Workload Architecture Batchsize Hardware Flopcalculationmethod KeyParameters
bnl-resnet1[1] CNN(ResNet152) 512(64/GPU) 1node×8H100 11.3GFLOPs/image×512×3 Imagesize:32×32,Dataset:CIFAR-10
(50K),Epochs:200,Learningrate:0.05
bnl-resnet2[1] CNN(ResNet152) 4096(512/GPU) 1node×8H100 11.3GFLOPs/image×4096×3 Imagesize:32×32,Dataset:CIFAR-10
(50K),Epochs:200,Learningrate:0.05
smc-resnet2[1] CNN(ResNet50) 3200(400/GPU) 1node×8H100 3.6GFLOPs/image×3200×3 Imagesize:224×224,Dataset:ImageNet
(1.28M),Epochs:35,Learningrate:
0.011
smc-resnet1[8] CNN(ResNet50) 3200(50/GPU) 8nodes×8H100 3.6GFLOPs/image×3200×3 Imagesize:224×224,Dataset:ImageNet
(1.28M),Epochs:35,Learningrate:
0.011
bnl-llama-13b[1] LLM(Llama2-13B) 64 1node×8H100 Narayananformula(equation(10)) Hiddensize:5120,Layers:40,Sequence
length:4096,TP:4,PP:1,CP:1,
Learningrate:0.00002
smc-llama-70b[1] LLM(Llama2-70B) 4 1node×8H100 Narayananformula(equation(10)) Hiddensize:8192,Layers:80,Sequence
length:4096,TP:4,PP:1,CP:1,
Learningrate:0.0004
smc-llama-70b[8] LLM(Llama2-70B) 8 8nodes×8H100 Narayananformula(equation(10)) Hiddensize:8192,Layers:80,Sequence
length:4096,TP:4,PP:1,CP:2,
Learningrate:0.00036
smc-llama-70b[64] LLM(Llama2-70B) 64 64nodes×8H100 Narayananformula(equation(10)) Hiddensize:8192,Layers:80,Sequence
length:4096,TP:4,PP:1,CP:2,
Learningrate:0.0005
smc-gpt3-175b[64] LLM(GPT3-175B) 128 64nodes×8H100 Narayananformula(equation(10)) Hiddensize:12288,Layers:96,Sequence
length:2048,TP:4,PP:8,CP:1,
Learningrate:0.00002
24

| Environ.Res.:Energy2(2025)045016 |     |     |     |     | ACNewkirketal |
| -------------------------------- | --- | --- | --- | --- | ------------- |
TableD2.FullLOOCVsteepnesscoefficientstability—potentialoutlierbolded.
| LOOCVresults |     | Asymptoticmodel |     | Sigmoidmodel |     |
| ------------ | --- | --------------- | --- | ------------ | --- |
α
| Held-outworkload  |     |      |     | k     | x0    |
| ----------------- | --- | ---- | --- | ----- | ----- |
| Fulldata          |     | 5.55 |     | 1.12  | 11.46 |
| SMC-GPT3-175B[64] |     | 5.98 |     | 1.28  | 11.45 |
| SMC-Llama-70B[64] |     | 5.2  |     | 1.07  | 11.58 |
| SMC-Llama-70B[8]  |     | 6.1  |     | 1.18  | 11.41 |
| SMC-Llama-70B[1]  |     | 5.58 |     | 0.97  | 11.46 |
| BNL-Llama-13B[1]  |     | 6.05 |     | 1.31  | 11.45 |
| SMC-ResNet2[1]    |     | 5.7  |     | 1.11  | 11.45 |
| SMC-ResNet1[8]    |     | 5.54 |     | 0.83  | 11.44 |
| BNL-Resnet1[1]    |     | 4.64 |     | 0.006 | 9.21  |
| BNL—-Resnet2[1]   |     | 5.23 |     | 1.24  | 11.45 |
| LOOCVsummary      |     | α    |     | k     | x0    |
| Mean              |     | 5.56 |     | 1.01  | 11.24 |
| StdDev            |     | 0.43 |     | 0.4   | 0.72  |
| CoV(%)            |     | 7.7  |     | 39.6  | 6.4   |
TableD3.Validationdatasetsummary.
Workload Arch. Parameters Nodes P (kW) Energy(kWh) Duration(Hours) FLOPS/Node Source
avg
| DellLlama-70B[8] | LLM 70B | 8 7.29 | 5.54 | 0.10 | 2.29×101⁵ Dell |
| ---------------- | ------- | ------ | ---- | ---- | -------------- |
2.29×101⁵
| SMCLlama-70B[8] | LLM 70B | 8 7.73 | 5.43 | 0.09 | SMC |
| --------------- | ------- | ------ | ---- | ---- | --- |
4.87×1012
| UNet-19M-1[1] | CNN 19M | 1 6.41 | 1.43 | 0.22 | SMC           |
| ------------- | ------- | ------ | ---- | ---- | ------------- |
| UNet-19M-2[9] | CNN 19M | 9 5.90 | 3.06 | 0.06 | 6.96×1011 SMC |
References
[1] IEA2024Worldenergyoutlookinternationalenergyagency(WorldEnergyOutlook)(availableat:www.iea.org/reports/world-
energy-outlook-2024)
[2] LeCunY,BengioYandHintonG2015DeeplearningNature521436–44
[3] VaswaniAetal2017AttentionisallyouneedProc.ofthe31stInt.Conf.onNeuralInformationProcessingSystems(RedHook,NY,
USA)pp6000–10
[4] SuttonR2019ThebitterlessonIncompleteIdeas1338(availableat:www.incompleteideas.net/IncIdeas/BitterLesson.html)
[5] BuchananB2020TheAItriadandwhatitmeansfornationalsecuritystrategy(CenterforSecurityandEmergingTechnology)
(availableat:https://cset.georgetown.edu/publication/the-ai-triad-and-what-it-means-for-national-security-strategy/)(Assessed
7June2024)
[6] RenJandXuL2015OnvectorizationofdeepconvolutionalneuralnetworksforvisiontasksProc.AAAIConf.onArtificial
Intelligencevol29(availableat:https://ojs.aaai.org/index.php/AAAI/article/view/9488)
[7] WengLandBrockmanG2022Techniquesfortraininglargeneuralnetworks(availableat:https://openai.com/research/
techniques-for-training-large-neural-networks)(Assessed20February2024)
[8] KhanSMandMannA2020AIchips:whattheyareandwhytheymatter(CenterforSecurityandEmergingTechnology)pp22–
23(availableat:https://cset.georgetown.edu/publication/ai-chips-what-they-are-and-why-they-matter/)(Accessed12January
2024)
[9] NarayananDetal2021Efficientlarge-scalelanguagemodeltrainingonGPUclustersusingmegatron-LMProc.Int.Conf.for
HighPerformanceComputing,Networking,StorageandAnalysis(ACM)pp1–15(availableat:https://dl.acm.org/doi/10.1145/
3458817.3476209)
[10] MasanetE,ShehabiAandKoomeyJG2013Characteristicsoflow-carbondatacentresNat.Clim.Change.3627–30
[11] WuCJetal2022SustainableAI:environmentalimplications,challengesandopportunitiesProc.MachineLearningandSystems
pp795–813
[12] KaackLH,DontiPL,StrubellE,KamiyaG,CreutzigFandRolnickD2022Aligningartificialintelligencewithclimatechange
mitigationNat.Clim.Change12518–27
[13] GuptaUetal2020chasingcarbon:theelusiveenvironmentalfootprintofcomputing(arXiv:2011.02839)
[14] GuptaUetal2022ACT:designingsustainablecomputersystemswithanarchitecturalcarbonmodelingtoolProc.49thAnnual
Int.Symp.onComputerArchitecture(AssociationforComputingMachinery)pp784–99
[15] MalmodinJ,LövehagenN,BergmarkPandLundénD2024ICTsectorelectricityconsumptionandgreenhousegasemissions—
2020outcomeSSRNElectron.J.48102701
[16] AcunBetal2023Carbonexplorer:aholisticframeworkfordesigningcarbonawaredatacentersProc.28thACMInt.Conf.on
ArchitecturalSupportforProgrammingLanguagesandOperatingSystems(ASPLOS2023)(AssociationforComputingMachinery)
vol2pp118–32
[17] WangJetal2024Designingcloudserversforlowercarbon2024ACM/IEEE51stAnnualInt.Symp.ComputerArchitecture(ISCA)
(IEEE)pp452–70(availableat:https://ieeexplore.ieee.org/document/10609689/)
[18] BelkhirLandElmeligiA2018AssessingICTglobalemissionsfootprint:trendsto2040&recommendationsJ.Clean.Prod.
177448–63
25

Environ.Res.:Energy2(2025)045016 ACNewkirketal
[19] SchneiderIetal2025Life-cycleemissionsofAIhardware:acradle-to-graveapproachandgenerationaltrends(arXiv:2502.01671
[cs.AR])
[20] FalkSetal2025Morethancarbon:cradle-to-graveenvironmentalimpactsofGenAItrainingontheNvidiaA100GPU
(arXiv:2509.00093[cs.CY])
[21] ElsworthCetalMeasuringtheenvironmentalimpactofdeliveringAIatGoogleScale(availableat:http://arxiv.org/abs/2508.
15734)(Assessed10November2025)
[22] MyttonD2021DatacentrewaterconsumptionnpjCleanWater411
[23] SiddikMAB,ShehabiAandMarstonL2021TheenvironmentalfootprintofdatacentersintheUnitedStatesEnviron.Res.Lett.
16064017
[24] LuccioniAS,JerniteYandStrubellE2024Powerhungryprocessing:wattsdrivingthecostofAIdeployment?Proc.2024ACM
Conf.onFairness,Accountability,andTransparency(AssociationforComputingMachinery)pp85–99(availableat:https://dl.
acm.org/doi/10.1145/3630106.3658542)
[25] BouzaL,BugeauAandLannelongueL2023Howtoestimatecarbonfootprintwhentrainingdeeplearningmodels?Aguideand
reviewEnviron.Res.Commun.5115014
[26] CaspartRetal2022PreciseenergyconsumptionmeasurementsofheterogeneousartificialintelligenceworkloadsHigh
PerformanceComputingISCHighPerformance2022InternationalWorkshopsedHAnzt,ABienz,PLuszczekandMBaboulin
(Springer)pp108–21
[27] DelReyS,Martínez-FernándezS,CruzLandFranchX2023DoDLmodelsandtrainingenvironmentshaveanimpacton
energyconsumption?202349thEuromicroConf.onSoftwareEngineeringandAdvancedApplications(SEAA)pp150–8(available
at:https://ieeexplore.ieee.org/abstract/document/10371661)
[28] KaplanJetalScalinglawsforneurallanguagemodels(arXiv:2001.08361)
[29] BrownTBetal2020Languagemodelsarefew-shotlearners(arXiv:2005.14165)
[30] StrubellE,GaneshAandMcCallumA2019EnergyandpolicyconsiderationsfordeeplearninginNLP(arXiv:1906.02243)
[31] DodgeJetal2022MeasuringthecarbonintensityofAIincloudinstancesProc.2022ACMConf.onFairness,Accountability,and
TransparencyFAccT’22(AssociationforComputingMachinery)pp1877–94
[32] PatelD,NishballDandOntiverosJE2024AIdatacenterenergydilemma—raceforAIdatacenterspace(availableat:www.
semianalysis.com/p/ai-datacenter-energy-dilemma-race)
[33] PatelPetal2024CharacterizingpowermanagementopportunitiesforLLMsinthecloudProc.29thACMInt.Conf.on
ArchitecturalSupportforProgrammingLanguagesandOperatingSystems(ASPLOS’24)vol3(AssociationforComputing
Machinery)pp207–22
[34] PattersonD,GonzalezJ,HölzleU,LeQ,LiangC,MunguiaL-M,RothchildD,SoDR,TexierMandDeanJ2022Thecarbon
footprintofmachinelearningtrainingwillplateau,thenshrink(availableat:http://arxiv.org/abs/2204.05149[cs.LG])
[35] LuccioniAS,ViguierSandLigozatAL2023EstimatingthecarbonfootprintofBLOOM,a176BparameterlanguagemodelJ.
Mach.Learn.Res.241–15
[36] deVriesA2023ThegrowingenergyfootprintofartificialintelligenceJoule102191-94(availableat:www.sciencedirect.com/
science/article/pii/S2542435123003653)
[37] FaizAetal2023LLMCarbon:modelingtheend-to-endcarbonfootprintoflargelanguagemodels(arXiv:2309.14393)
[38] LacosteA,LuccioniA,SchmidtVandDandresT2019Quantifyingthecarbonemissionsofmachinelearning(availableat:
https://doi.org/10.48550/arXiv.1910.09700)
[39] BerthelotA,JayM,LefevreLandCaronE2023Estimatingtheenvironmentalimpactofgenerative-AIservicesusinganLCA-
basedmethodologyProcediaCIRP122707–12
[40] TouvronHetal2023Llama2:openfoundationandfine-tunedchatmodels(arXiv:2307.09288)
[41] MetaAILlama3ModelCard2024(availableat:https://github.com/meta-llama/llama3/blob/main/MODEL_CARD.md)
(Assessed9April2025)
[42] HendersonP,HuJ,RomoffJ,BrunskillE,JurafskyDandPineauJ2020Towardsthesystematicreportingoftheenergyandcar-
bonfootprintsofmachinelearning(arXiv:2002.05651)
[43] FarrellSetal2021MLPerfTMHPC:aholisticbenchmarksuiteforscientificmachinelearningonHPCsystems2021IEEE/ACM
WorkshoponMachineLearninginHighPerformanceComputingEnvironments(MLHPC)pp33–45(availableat:https://
ieeexplore.ieee.org/abstract/document/9653178)
[44] AlbenJ2024ComputingintheeraofgenerativeAI2024IEEEInt.Solid-StateCircuitsConf.(ISSCC)pp26–28(availableat:
https://ieeexplore.ieee.org/abstract/document/10454562)
[45] PattersonDetal2021Carbonemissionsandlargeneuralnetworktraining(arXiv:2104.10350)
[46] ShankarSandReutherA2022TrendsinenergyestimatesforcomputinginAI/machinelearningaccelerators,supercomputers,
andcompute-intensiveapplications2022IEEEHighPerformanceExtremeComputingConf.(HPEC)pp1–8(availableat:https://
ieeexplore.ieee.org/abstract/document/9926296?casa_token=5sj8DvqBG7oAAAAA:ScbNdWr1AQ6ODubRKK5P36SZC-
3yV_yLmSUW1h2MbkRVZdj87yBuBGjrPp8QSg18ET2eqQbS)
[47] CottierB,RahmanR,FattoriniL,MaslejNandOwenD2024TherisingcostsoftrainingfrontierAImodels(arXiv:2405.21015)
[48] LatifI,NewkirkAC,CarboneMR,MunirA,LinY,KoomeyJ,YuXandDongZ2025Single-nodepowerdemandduringAI
training:measurementsonan8-GPUNVIDIAH100systemIEEEAccess1361740–7
[49] GrattafioriAetal2024TheLlama3herdofmodels(arXiv:2407.21783)
[50] GroeneveldDetal2024OLMo:acceleratingthescienceoflanguagemodels(arXiv:2402.00838)
[51] FernandezJetal2024hardwarescalingtrendsanddiminishingreturnsinlarge-scaledistributedtraining(arXiv:2411.13055)
[52] TschandAetal2025MLPerfpower:benchmarkingtheenergyefficiencyofmachinelearningsystemsfrommicrowattstomega-
wattsforsustainableAI(arXiv:2410.12032)
[53] NVIDIA2024NVIDIADGXsuperpoddatacenterdesignreferenceNVIDIA
[54] CameronACandMillerDL2010RobustinferencewithclustereddataHandbookofEmpiricalEconomicsandFinance
(ChapmanandHall/CRC)pp1–28
[55] CameronACandMillerDL2015Apractitioner’sguidetocluster-robustinferenceJ.Hum.Resour.50317–72
[56] HodakM,GorkovenkoMandDholakiaA2019Towardspowerefficiencyindeeplearningondatacenterhardware2019IEEE
Int.Conf.onBigData(BigData)pp1814–20(availableat:https://ieeexplore.ieee.org/document/9005632)
[57] MöbiusC,DargieWandSchillA2014Powerconsumptionestimationmodelsforprocessors,virtualmachines,andserversIEEE
Trans.ParallelDistrib.Syst.251600–14
26

Environ.Res.:Energy2(2025)045016 ACNewkirketal
[58] TsirogiannisD,HarizopoulosSandShahMA2010AnalyzingtheenergyefficiencyofadatabaseserverProc.2010ACM
SIGMODInt.Conf.onManagementofDat(SIGMOD’10)(AssociationforComputingMachinerypp231–42
[59] MolkaD,HackenbergD,SchöneRandMüllerMS2010Characterizingtheenergyconsumptionofdatatransfersandarithmetic
operationsonx86−64processorsInt.Conf.onGreenComputingpp123–33
[60] AklSG2006ThreecounterexamplestodispelthemythoftheuniversalcomputerParallelProcess.Lett.16381–403
[61] AmodeiD,HernandezD,SastryG,ClarkJ,BrockmanGandSutskeverI2018AIandcompute(availableat:https://openai.com/
index/ai-and-compute/)
[62] AlbanieS2019MemoryconsumptionandFLOPcountestimatesforconvnets(availableat:https://github.com/albanie/convnet-
burden?tab=MIT-1-ov-file)(Assessed18April2025)
[63] GregersenT,PatelPandChoukseE2025Input-dependentpowerusageinGPUsProc.SC’24WorkshopsoftheInt.Conf.onHigh
PerformanceComputing,Network,Storage,andAnalysis(SC-W’24)(IEEEPress)pp1872–7
[64] DuNetal2022GLaM:efficientscalingoflanguagemodelswithmixture-of-experts(arXiv:2112.06905)
[65] HoffmannJetal2024Trainingcompute-optimallargelanguagemodelsProc.36thInt.Conf.onNeuralInformationProcessing
Systems(NIPS’22)(CurranAssociatesInc.)(availableat:http://arxiv.org/abs/2203.15556)
[66] RaeJWetal2022Scalinglanguagemodels:methods,analysis&insightsfromtraininggopher(arXiv:2112.11446)
[67] JayM,OstapencoV,LefevreL,TrystramD,OrgerieACandFichelB2023Anexperimentalcomparisonofsoftware-basedpower
meters:focusonCPUandGPU2023IEEE/ACM23rdInt.Symp.onCluster,CloudandInternetComputing(Ccgrid)pp106–18
[68] SeveriniTAandWongWH1992ProfilelikelihoodandconditionallyparametricmodelsAnn.Stat.201768–802
[69] DelestracPetal2024AnalyzingGPUenergyconsumptionindatamovementandstorage2024IEEE35thInt.Conf.on
Application-specificSystems,ArchitecturesandProcessors(ASAP)(IEEE)pp143–51(availableat:https://ieeexplore.ieee.org/
document/10631142/)
[70] LiBetal2022AI-enablingworkloadsonlarge-scaleGPU-acceleratedsystem:characterization,opportunities,andimplications
2022IEEEInt.Symp.onHigh-PerformanceComputerArchitecture(HPCA)pp1224–37(availableat:https://ieeexplore.ieee.org/
abstract/document/9773216)
[71] HeK,ZhangX,RenSandSunJ2015Deepresiduallearningforimagerecognition(arXiv:1512.03385)
[72] GovindA,BhalachandraS,ZhaoZ,RrapajE,AustinBandNamHA2023comparingpowersignaturesofHPCworkloads:
machinelearningvssimulationProc.SC’23WorkshopsoftheInt.Conf.onHighPerformanceComputing,Network,Storage,and
Analysis(SC-W’23)(AssociationforComputingMachinery)pp1890–3
[73] WangX,NaC,StrubellE,FriedlerSandLuccioniS2023Energyandcarbonconsiderationsoffine-tuningBERT(arXiv:2311.
10267)
[74] ArafaYetal2020Verifiedinstruction-levelenergyconsumptionmeasurementforNVIDIAGPUsProc.17thACMInt.Conf.on
ComputingFrontierspp60–70(availableat:http://arxiv.org/abs/2002.07795)
[75] YouJ,ChungJWandChowdhuryM2023Zeus:understandingandoptimizing{GPU}energyconsumptionof{DNN}training
202320thUSENIXSymp.onNetworkedSystemsDesignandImplementation(NSDI23)pp119–39(availableat:www.usenix.org/
conference/nsdi23/presentation/you)
[76] YangZ,AdamekKandArmourW2024Part-timepowermeasurements:nvidia-smi’slackofattention(arXiv:2312.02741)
[77] ShuklaP,AgurenD,BurdT,CoskunAKandKalamatianosJ2023Temperature-awaresizingofmulti-chipmoduleaccelerators
formulti-DNNworkloads2023Design,Automation&TestinEuropeConf.&Exhibition(DATE)pp1–6(availableat:https://
ieeexplore.ieee.org/abstract/document/10137047)
[78] MeiX,YungLS,ZhaoKandChuX2013AmeasurementstudyofGPUDVFSonenergyconservationProc.WorkshoponPower-
AwareComputingandSystems(HotPower’13)(AssociationforComputingMachinery)pp1–5
[79] PriceDC,ClarkMA,BarsdellBR,BabichRandGreenhillLJ2016Optimizingperformance-per-wattonGPUsinhighper-
formancecomputingComput.Sci.Res.Dev.31185–93
[80] AcunF,ZhaoZ,AustinB,CoskunAKandWrightNJ2024AnalysisofpowerconsumptionandGPUpowercappingforMILC
SC24-W:WorkshopsoftheInt.Conf.forHighPerformanceComputing,Networking,StorageandAnalysis(IEEE)pp1856–61(avail-
ableat:https://ieeexplore.ieee.org/document/10820715/)
[81] TangZ,WangY,WangQandChuX2019TheimpactofGPUDVFSontheenergyandperformanceofdeeplearning:anempir-
icalstudyProc.TenthACMInt.Conf.onFutureEnergySystems(e-Energy’19)(AssociationforComputingMachinery)pp315–25
[82] StojkovicJetal2025TAPAS:thermal-andpower-awareschedulingforLLMinferenceincloudplatforms(arXiv:2501.02600)
[83] KongR,ZhangH,TangM,ZouH,TianCandDingT2024Enhancingdatacentercoolingefficiencyandability:acomprehens-
ivereviewofdirectliquidcoolingtechnologiesEnergy308132846
[84] BeberideD,ReganyD,CamarasaJ,BarrauJandVilarrubíM2024Performanceassessmentofanadvanceddirect-to-chipliquid
coolingsolutioninrealconditionsinsideadatacentre202430thInt.WorkshoponThermalInvestigationsofICsandSystems
(THERMINIC)pp1–5(availableat:https://ieeexplore.ieee.org/abstract/document/10732550)
[85] NarayananA,WangQ,OzgucSandBonnerRW2024Investigationofserverleveldirect-to-chiptwophasecoolingsolutionfor
highpowerGPUsASMEDigitalCollect.(https://doi.org/10.1115/IPACK2024-141261)
[86] KulkarniD,TiptonR,LekaE,BankstonJ,WangQandKingJ2025Pumped2prefrigerant-baseddirectliquidcooling(DLC)
technologyfornextgenerationAIclusterswithhighTDPacceleratorsOpenComputeProject(availableat:www.opencompute.
org/documents/2p-refrigerant-based-dlc-wp-v1-pdf-1)
[87] HuangY,LiuB,XuS,BaoC,ZhongYandZhangC2024Experimentalstudyontheimmersionliquidcoolingperformanceof
high-powerdatacenterserversEnergy297131195
[88] LatifI,ShafiqueMA,UllahH,NewkirkAC,YuXandMunirA2025Coolingmatters:benchmarkinglargelanguagemodelsand
vision-languagemoavailableat:delsonliquid-cooledversusair-cooledH100GPUsystems(arXiv:2507.16781)
[89] DavePandKnightWMeta’snextllamaAImodelsaretrainingonaGPUcluster‘biggerthananything’Else.Wired(availableat:
www.wired.com/story/meta-llama-ai-gpu-training/)
[90] GoogleDataCenters2024Efficiency—datacenters—Google(availableat:www.google.com/about/datacenters/efficiency/)
(Assessed21November2024)
[91] UnitedStatesEnvironmentalProtectionAgency(EPA)20242022Emissions&generationresourceintegrateddatabase(eGRID)
(OfficeofAtmosphericProtection,CleanAirMarketsDivision)(availableat:www.epa.gov/egrid)
[92] MasanetE,LeiNandKoomeyJ2024TobetterunderstandAI’sgrowingenergyuse,analystsneedadatarevolutionJoule
82427–36
[93] ShehabiAetal2024UnitedStatesdatacenterenergyusagereport(LawrenceBerkeleyNationalLab)
27

Environ.Res.:Energy2(2025)045016 ACNewkirketal
[94] MasanetE,ShehabiA,LeiN,SmithSandKoomeyJG2020recalibratingglobaldatacenterenergy-useestimatesScience
367984–6
[95] JonesN2018Howtostopdatacentresfromgobblinguptheworld’selectricityNature561163–6
[96] ShehabiA,SmithSJ,MasanetEandKoomeyJG2018DatacentergrowthintheUnitedStates:decouplingthedemandforser-
vicesfromelectricityuseEnviron.Res.Lett.13124030
[97] ZhangY,ZhaoY,DaiS,NieB,MaH,LiJ,MiaoQ,JinY,TanLandDingY2022Coolingtechnologiesfordatacentresandtele-
communicationbasestations—acomprehensivereviewJ.Clean.Prod.334130280
[98] MossS2023MetadetailsAIdatacenterredesignthatledtofacilitiesbeingscrapped(availableat:www.datacenterdynamics.com/
en/analysis/meta-details-ai-data-center-redesign-that-led-to-facilities-being-scrapped/)
[99] ChienAA,LinL,NguyenH,RaoV,SharmaTandWijayawardanaR2023ReducingthecarbonimpactofgenerativeAIinfer-
ence(todayandin2035)Proc.2ndWorkshoponSustainableComputerSystems(HotCarbon’23)(AssociationforComputing
Machinery)pp1–7
[100] ExecutiveOrder14110Safe,Secure,andTrustworthyDevelopmentandUseofArtificialIntelligence,88Fed.Registry
[101] LiY,MugheesM,ChenYandLiYR2024TheunseenAIdisruptionsforpowergrids:LLM-inducedtransients(arXiv:2409.
11416)
[102] BatesN,GhatikarG,AbdullaG,KoenigGA,BhalachandraS,SheikhalishahiM,PatkiT,RountreeBandPooleS2015Electrical
gridandsupercomputingcenters:aninvestigativeanalysisofemergingopportunitiesandchallengesInform.Spektrum.
38111–27
[103] ChoukseE,WarrierB,HeathS,BelmontL,ZhaoA,KhanHAandSainiN2025PowerstabilizationforAItrainingdatacenters
(arXiv:2508.14318)
[104] ValverdeG,PierrouG,KrajacicJandHugGForcedoscillationsinpowersystemsinducedbyAIworkloadsindatacenters
AuthoreaPrepr.(https://doi.org/10.36227/techrxiv.176127304.46362185/v1)
[105] AbdulveleevIR,KhramshinTR,KornilovGPandAbdulveleevaRR2021ExperimentalstudyoftheimpactofaDCelectricarc
furnaceonapowergrid2021Int.Conf.onIndustrialEngineering,ApplicationsandManufacturing(ICIEAM)pp214–8(available
at:https://ieeexplore.ieee.org/abstract/document/9446320)
[106] YanJ,HuangY,GuptaA,GuptaA,LiuC,LiJandChengL2022Energy-awaresystemsforreal-timejobschedulinginclouddata
centers:adeepreinforcementlearningapproachComput.Electr.Eng.99107688
[107] FahadM,ShahidA,ManumachuRRandLastovetskyA2019Acomparativestudyofmethodsformeasurementofenergyof
computingEnergies122204
[108] HuKandHuK2023ChatGPTsetsrecordforfastest-growinguserbase—analystnoteReuters(availableat:www.reuters.com/
technology/chatgpt-sets-record-fastest-growing-user-base-analyst-note-2023-02-01/)
[109] PatelDandNishballD.2024NvidiaBlackwellPerfTCOAnalysis—B100vsB200vsGB200NVL72(availableat:www.
semianalysis.com/p/nvidia-blackwell-perf-tco-analysis)
[110] AlexCN2025AITrainingNodeLevelPowerDrawCarnegieMellonUniversity(https://doi.org/10.1184/R1/29067572.v1)
[111] MillerC2022ChipWar:TheFightfortheWorld’sMostCriticalTechnology(Scribner)p464
[112] Ben-NunTandHoeflerT2019Demystifyingparallelanddistributeddeeplearning:anin-depthconcurrencyanalysisACM
Comput.Surv.521–43
[113] MoorheadP2024GoogleprovidesmoredetailsonitscloudgenerativeAIplayatnexteventForbes(availableat:www.forbes.
com/sites/patrickmoorhead/2023/09/12/google-provides-more-details-on-its-cloud-generative-ai-play-at-next-event/)
[114] NvidiaCD2024PoweredbyA.I.BoomReportsSoaringRevenueandProfitsTheNewYorkTimes(availableat:www.nytimes.
com/2024/05/22/technology/nvidia-quarterly-earnings-results.html)
[115] MaR,GeorganasE,HeineckeA,GribokS,BoutrosAandNurvitadhiE2022FPGA-basedAIsmartNICsforscalabledistributed
AItrainingsystemsIEEEComput.Arch.Lett.2149–52
[116] SartorSandThompsonNNeuralscalinglawsforembodiedAI
[117] VerdecchiaR,SallouJandCruzL2023AsystematicreviewofgreenAIWIREsData.Mining.Knowl.Discov.13e1507
[118] AvelarVandDonovanP2023TheAIDisruption:ChallengesandGuidanceforDataCenterDesign(SchneiderElectric)
[119] JouppiNPetal2017In-datacenterperformanceanalysisofatensorprocessingunitProc.44thAnnualInt.Symp.onComputer
Architecture(ISCA’17)AssociationforComputingMachinerypp1–12
[120] QasaimehM,DenolfK,LoJ,VissersK,ZambrenoJandJonesPH2019ComparingenergyefficiencyofCPU,GPUandFPGA
implementationsforvisionkernels2019IEEEInt.Conf.onEmbeddedSoftwareandSystems(ICESS)pp1–8(availableat:https://
ieeexplore.ieee.org/abstract/document/8782524)
[121] DesislavovR,Martínez-PlumedFandHernández-OralloJ2023TrendsinAIinferenceenergyconsumption:beyondthe
performance-vs-parameterlawsofdeeplearningSustain.Comput.38100857
[122] HazelwoodKetal2018AppliedmachinelearningatFacebook:adatacenterinfrastructureperspective2018IEEEInt.Symp.on
HighPerformanceComputerArchitecture(HPCA)pp620–9(availableat:https://ieeexplore.ieee.org/document/8327042)
[123] SamsiSetal2023Fromwordstowatts:benchmarkingtheenergycostsoflargelanguagemodelinference2023IEEEHigh
PerformanceExtremeComputingConf.(HPEC)pp1–9(availableat:https://ieeexplore.ieee.org/abstract/document/10363447)
[124] WangZ,BashC,ToliaN,MarwahM,ZhuXandRanganathanP2009Optimalfanspeedcontrolforthermalmanagement
ofserversASME2009InterPACKConf.(ASMEDC)vol2pp709–19(availableat:https://asmedigitalcollection.asme.org/
InterPACK/proceedings/InterPACK2009/43604/709/335758)
[125] JorgensenR1999FanEngineering9thedn
28
