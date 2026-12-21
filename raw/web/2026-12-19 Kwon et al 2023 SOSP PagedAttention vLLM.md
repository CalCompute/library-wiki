---
url: https://web.archive.org/web/20250710074326id_/https://dl.acm.org/doi/pdf/10.1145/3600006.3613165
fetched: 2026-12-19
publisher: "ACM SOSP 2023 (Internet Archive capture 2025-07-10)"
published: 2023-10-23
original: 2026-12-19 Kwon et al 2023 SOSP PagedAttention vLLM.pdf
license: "CC BY 4.0"
rehost: yes
---

_Markdown copy of 2026-12-19 Kwon et al 2023 SOSP PagedAttention vLLM.pdf, made 2026-12-20. The original is the authority._
Efficient Memory Management for Large Language
Model Serving with PagedAttention
WoosukKwon1,∗ ZhuohanLi1,∗ SiyuanZhuang1 YingSheng1,2 LianminZheng1 CodyHaoYu3
JosephE.Gonzalez1 HaoZhang4 IonStoica1
1UCBerkeley 2StanfordUniversity 3IndependentResearcher 4UCSanDiego
Abstract
40
Highthroughputservingoflargelanguagemodels(LLMs)
requiresbatchingsufficientlymanyrequestsatatime.How-
30
ever,existingsystemsstrugglebecausethekey-valuecache KV
(KV cache) memory for each request is huge and grows Parameters Cache
(26GB, 65%) (>30%) 20
andshrinksdynamically.Whenmanagedinefficiently,this
memorycanbesignificantlywastedbyfragmentationand
redundantduplication,limitingthebatchsize.Toaddress Others
thisproblem,weproposePagedAttention,anattentional- NVIDIA A100 40GB
gorithminspiredbytheclassicalvirtualmemoryandpag-
ingtechniquesinoperatingsystems.Ontopofit,webuild
vLLM,anLLMservingsystemthatachieves(1)near-zero
wasteinKVcachememoryand(2)flexiblesharingofKV
cache within and across requests to further reduce mem-
oryusage.OurevaluationsshowthatvLLMimprovesthe
throughputofpopularLLMsby2-4×withthesamelevel
of latency compared to the state-of-the-art systems, such
asFasterTransformerandOrca.Theimprovementismore
pronouncedwithlongersequences,largermodels,andmore
complexdecodingalgorithms.vLLM’ssourcecodeispublicly
availableathttps://github.com/vllm-project/vllm.
1 Introduction
Theemergenceoflargelanguagemodels(LLMs)likeGPT[5,
37]andPaLM[9]haveenablednewapplicationssuchaspro-
grammingassistants[6,18]anduniversalchatbots[19,35]
thatarestartingtoprofoundlyimpactourworkanddaily
routines.Manycloudcompanies[34,44]areracingtopro-
videtheseapplicationsashostedservices.However,running
theseapplicationsisveryexpensive,requiringalargenum-
ber of hardware accelerators such as GPUs. According to
recentestimates,processinganLLMrequestcanbe10×more
expensivethanatraditionalkeywordquery[43].Giventhese
highcosts,increasingthethroughput—andhencereducing
This work is licensed under a Creative Commons Attribution International
4.0 License.
SOSP ’23, October 23–26, 2023, Koblenz, Germany
© 2023 Copyright held by the owner/author(s).
ACM ISBN 979-8-4007-0229-7/23/10.
https://doi.org/10.1145/3600006.3613165
)BG(
egasu
yromeM
Existing systems vLLM
Parameter size
1.2k
0.8k
0.4k
0
0 10 20 30 40
Batch size (# requests)
)s/nekot(
tuphguorhT
Figure1.Left:MemorylayoutwhenservinganLLMwith
13B parameters on NVIDIA A100. The parameters (gray)
persistinGPUmemorythroughoutserving.Thememory
fortheKVcache(red)is(de)allocatedperservingrequest.
A small amount of memory (yellow) is used ephemerally
foractivation.Right:vLLMsmoothsouttherapidgrowth
curveofKVcachememoryseeninexistingsystems[31,60],
leadingtoanotableboostinservingthroughput.
thecostperrequest—ofLLMserving systemsisbecoming
moreimportant.
AtthecoreofLLMsliesanautoregressiveTransformer
model[53].Thismodelgenerateswords(tokens),oneata
time,basedontheinput(prompt)andtheprevioussequence
oftheoutput’stokensithasgeneratedsofar.Foreachre-
quest,thisexpensiveprocessisrepeateduntilthemodelout-
putsaterminationtoken.Thissequentialgenerationprocess
makestheworkloadmemory-bound,underutilizingthecom-
putationpowerofGPUsandlimitingtheservingthroughput.
Improvingthethroughputispossiblebybatchingmulti-
plerequeststogether.However,toprocessmanyrequests
in a batch, the memory space for each request should be
efficientlymanaged.Forexample,Fig.1(left)illustratesthe
memorydistributionfora13B-parameterLLMonanNVIDIA
A100GPUwith40GBRAM.Approximately65%ofthemem-
oryisallocatedforthemodelweights,whichremainstatic
duringserving.Closeto30%ofthememoryisusedtostore
thedynamicstatesoftherequests.ForTransformers,these
statesconsistofthekeyandvaluetensorsassociatedwiththe
attentionmechanism,commonlyreferredtoasKVcache[41],
whichrepresentthecontextfromearliertokenstogener-
ate new output tokens in sequence. The remaining small
∗Equalcontribution.
611

100
80
60
40
20
0
Orca Orca Orca vLLM
(Max) (Pow2) (Oracle)
)%(
egasu
ehcac
VK
decodingalgorithms, such asparallel sampling andbeam
Token states Reservation Internal frag. E & x O te t r h n e a r l s frag. search,thatgeneratemultipleoutputsperrequest.Inthese
scenarios,therequestconsistsofmultiplesequencesthatcan 8.9
partiallysharetheirKVcache.However,memorysharingis
41.6 36.6
notpossibleintheexistingsystemsbecausetheKVcacheof
57.3 thesequencesisstoredinseparatecontiguousspaces.
13.6 25.2 96.3 To address the above limitations, we propose PagedAt-
17.9
tention, an attention algorithm inspired by the operating
13.3
38.2 system’s(OS)solutiontomemoryfragmentationandshar-
20.4 26.8
ing:virtualmemorywithpaging.PagedAttentiondividesthe
request’sKVcacheintoblocks,eachofwhichcancontain
theattentionkeysandvaluesofafixednumberoftokens.In
PagedAttention,theblocksfortheKVcachearenotneces-
Figure2.Averagepercentageofmemorywastesindifferent
sarilystoredincontiguousspace.Therefore,wecanmanage
LLMservingsystemsduringtheexperimentin§6.2.
theKVcacheinamoreflexiblewayasinOS’svirtualmem-
ory:onecanthinkofblocksaspages,tokensasbytes,and
percentageofmemoryisusedforotherdata,includingac- requestsasprocesses.Thisdesignalleviatesinternalfrag-
tivations–theephemeraltensorscreatedwhenevaluating mentation by using relatively small blocks and allocating
theLLM.Sincethemodelweightsareconstantandtheac- themondemand.Moreover,iteliminatesexternalfragmen-
tivationsonlyoccupyasmallfractionoftheGPUmemory, tation as all blocks have the same size. Finally, it enables
thewaytheKVcacheismanagediscriticalindetermining memory sharing at the granularity of a block, across the
themaximumbatchsize.Whenmanagedinefficiently,the differentsequencesassociatedwiththesamerequestoreven
KVcachememorycansignificantlylimitthebatchsizeand acrossthedifferentrequests.
consequentlythethroughputoftheLLM,asillustratedin Inthiswork,webuildvLLM,ahigh-throughputdistributed
Fig.1(right). LLMservingengineontopofPagedAttentionthatachieves
Inthispaper,weobservethatexistingLLMservingsys- near-zerowasteinKVcachememory.vLLMusesblock-level
tems[31,60]fallshortofmanagingtheKVcachememory memorymanagementandpreemptiverequestscheduling
efficiently.ThisismainlybecausetheystoretheKVcacheof thatareco-designedwithPagedAttention.vLLMsupports
arequestincontiguousmemoryspace,asmostdeeplearning popularLLMssuchasGPT[5],OPT[62],andLLaMA[52]
frameworks[33,39]requiretensorstobestoredincontigu- withvaryingsizes,includingtheonesexceedingthememory
ousmemory.However,unlikethetensorsinthetraditional capacityofasingleGPU.Ourevaluationsonvariousmodels
deeplearningworkloads,theKVcachehasuniquecharac- andworkloadsshowthatvLLMimprovestheLLMserving
teristics:itdynamicallygrowsandshrinksovertimeasthe throughput by 2-4× compared to the state-of-the-art sys-
modelgeneratesnewtokens,anditslifetimeandlengthare tems[31,60],withoutaffectingthemodelaccuracyatall.The
notknownapriori.Thesecharacteristicsmaketheexisting improvementsaremorepronouncedwithlongersequences,
systems’approachsignificantlyinefficientintwoways: largermodels,andmorecomplexdecodingalgorithms(§4.3).
First,theexistingsystems[31,60]sufferfrominternaland Insummary,wemakethefollowingcontributions:
externalmemoryfragmentation.TostoretheKVcacheof • Weidentifythechallengesinmemoryallocationinserving
arequestincontiguousspace,theypre-allocate acontigu- LLMsandquantifytheirimpactonservingperformance.
ouschunkofmemorywiththerequest’smaximumlength • WeproposePagedAttention,anattentionalgorithmthat
(e.g., 2048 tokens). This can result in severe internal frag- operates on KV cache stored in non-contiguous paged
mentation, since the request’s actual length can be much memory, which is inspired by the virtual memory and
shorterthanitsmaximumlength(e.g.,Fig.11).Moreover, paginginOS.
eveniftheactuallengthisknownapriori,thepre-allocation • WedesignandimplementvLLM,adistributedLLMserving
isstillinefficient:Astheentirechunkisreservedduringthe enginebuiltontopofPagedAttention.
request’slifetime,othershorterrequestscannotutilizeany • WeevaluatevLLMonvariousscenariosanddemonstrate
partofthechunkthatiscurrentlyunused.Besides,external thatitsubstantiallyoutperformsthepreviousstate-of-the-
memoryfragmentationcanalsobesignificant,sincethepre- artsolutionssuchasFasterTransformer[31]andOrca[60].
allocatedsizecanbedifferentforeachrequest.Indeed,our
profilingresultsinFig.2showthatonly20.4%-38.2%ofthe
2 Background
KVcachememoryisusedtostoretheactualtokenstatesin
theexistingsystems. Inthissection,wedescribethegenerationandservingpro-
Second,theexistingsystemscannotexploittheopportu- ceduresoftypicalLLMsandtheiteration-levelscheduling
nitiesformemorysharing.LLMservicesoftenuseadvanced usedinLLMserving.
612

|                                          |     |     |     | Thepromptphasetakesthewholeuserprompt(𝑥 |     |     |     | ,...,𝑥 |
| ---------------------------------------- | --- | --- | --- | --------------------------------------- | --- | --- | --- | ------ |
| 2.1 Transformer-BasedLargeLanguageModels |     |     |     |                                         |     |     |     | 𝑛)     |
1
asinputandcomputestheprobabilityofthefirstnewto-
Thetaskoflanguagemodelingistomodeltheprobability
|     |     |     |     | 𝑃 ( 𝑥 | | 𝑥 , . . ., | 𝑥 ) |     |     |
| --- | --- | --- | --- | ----- | ------------ | --- | --- | --- |
(𝑥 ,. .. , 𝑥 𝑛) . k e n 𝑛 + 1 1 𝑛 . D u r in g th i s p ro c e s s , a ls o g e n e r-
| o f a l i st | o f t o k e n s 1 | S in c e l a n | g u a g e h as a | n a tu ra l |                      |                   |                        |                  |
| ------------ | ----------------- | -------------- | ---------------- | ----------- | -------------------- | ----------------- | ---------------------- | ---------------- |
|              |                   |                |                  | at e s th e | k e y ve c t o r s 𝑘 | , . . ., 𝑘 𝑛 a nd | v a lu e v e c t o r s | 𝑣 ,. . . , 𝑣 𝑛 . |
se q u e n ti a l o r d e ri ng , it is c o m m o n t o f a c t o ri z e th e jo in t p ro b - 1 1
|                                                      |     |     |     | Sinceprompttokens𝑥 |     | ,...,𝑥 areallknown,thecomputa- |     |     |
| ---------------------------------------------------- | --- | --- | --- | ------------------ | --- | ------------------------------ | --- | --- |
| abilityoverthewholesequenceastheproductofconditional |     |     |     |                    |     | 1 𝑛                            |     |     |
tionofthepromptphasecanbeparallelizedusingmatrix-
probabilities(a.k.a.autoregressivedecomposition[3]):
matrixmultiplicationoperations.Therefore,thisphasecan
𝑃(𝑥) =𝑃(𝑥 )·𝑃(𝑥 |𝑥 )···𝑃(𝑥 |𝑥 ,...,𝑥 ). efficientlyusetheparallelisminherentinGPUs.
|     | 1 2 | 1 𝑛 | 1 𝑛−1 | (1) |     |     |     |     |
| --- | --- | --- | ----- | --- | --- | --- | --- | --- |
Theautoregressivegenerationphasegeneratesthere-
Transformers[53]havebecomethedefactostandardar- mainingnewtokenssequentially.Atiteration𝑡,themodel
takesonetoken𝑥
chitectureformodelingtheprobabilityaboveatalargescale. 𝑛+𝑡 asinputandcomputestheprobability
ThemostimportantcomponentofaTransformer-basedlan- 𝑃(𝑥 𝑛+𝑡+1 |𝑥 ,...,𝑥 𝑛+𝑡)withthekeyvectors𝑘 ,...,𝑘 𝑛+𝑡 and
|                                                      |     |      |     |                   | 1                                        |     | 1   |     |
| ---------------------------------------------------- | --- | ---- | --- | ----------------- | ---------------------------------------- | --- | --- | --- |
|                                                      |     |      |     | valuevectors𝑣     | ,...,𝑣 𝑛+𝑡.Notethatthekeyandvaluevectors |     |     |     |
| guagemodelisitsself-attentionlayers.Foraninputhidden |     |      |     |                   | 1                                        |     |     |     |
|                                                      |     | R𝑛×𝑑 |     | atpositions1to𝑛+𝑡 |                                          |     |     |     |
state sequence (𝑥 ,...,𝑥 𝑛) ∈ , a self-attention layer −1arecachedatpreviousiterations,
1
firstapplieslineartransformationsoneachposition𝑖 toget onlythenewkeyandvaluevector𝑘 and𝑣 arecom-
𝑛+𝑡 𝑛+𝑡
thequery,key,andvaluevectors: putedatthisiteration.Thisphasecompleteseitherwhenthe
sequencereachesamaximumlength(specifiedbyusersor
𝑞 =𝑊 𝑥 , 𝑘 =𝑊 𝑥 , 𝑣 =𝑊 𝑥 . limitedbyLLMs)orwhenanend-of-sequence(<eos>)token
|     | 𝑖 𝑞 𝑖 | 𝑖 𝑘 𝑖 𝑖 | 𝑣 𝑖 | (2) |     |     |     |     |
| --- | ----- | ------- | --- | --- | --- | --- | --- | --- |
isemitted.Thecomputationatdifferentiterationscannot
Then,theself-attentionlayercomputestheattentionscore beparallelizedduetothedatadependencyandoftenuses
| 𝑎   |     |     |     | matrix-vectormultiplication,whichislessefficient.Asare- |     |     |     |     |
| --- | --- | --- | --- | ------------------------------------------------------- | --- | --- | --- | --- |
𝑖𝑗 bymultiplyingthequeryvectoratonepositionwithall
thekeyvectorsbeforeitandcomputetheoutput𝑜 asthe sult,thisphaseseverelyunderutilizesGPUcomputationand
𝑖
becomesmemory-bound,beingresponsibleformostportion
weightedaverageoverthevaluevectors:
ofthelatencyofasinglerequest.
√
|     | exp(𝑞 ⊤𝑘      | 𝑗/ 𝑑 ) | 𝑖       |                               |     |     |     |     |
| --- | ------------- | ------ | ------- | ----------------------------- | --- | --- | --- | --- |
|     | 𝑖             |        | ∑︁      | 2.3 BatchingTechniquesforLLMs |     |     |     |     |
|     | 𝑎 =           | √ , 𝑜  | = 𝑎 𝑣 . | (3)                           |     |     |     |     |
|     | 𝑖𝑗 (cid:205)𝑖 | 𝑖      | 𝑖𝑗 𝑗    |                               |     |     |     |     |
exp(𝑞 ⊤𝑘 𝑡/ 𝑑) 𝑗=1 ThecomputeutilizationinservingLLMscanbeimproved
|     | 𝑡=1 | 𝑖   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
bybatchingmultiplerequests.Becausetherequestsshare
BesidesthecomputationinEq.4,allothercomponents thesamemodelweights,theoverheadofmovingweightsis
intheTransformermodel,includingtheembeddinglayer, amortizedacrosstherequestsinabatch,andcanbeover-
feed-forwardlayer,layernormalization[2],residualconnec- whelmed by the computational overhead when the batch
tion[22],outputlogitcomputation,andthequery,key,and size is sufficiently large. However, batching the requests
valuetransformationinEq.2,areallappliedindependently toanLLMserviceisnon-trivialfortworeasons.First,the
| position-wiseinaformof𝑦 |     | 𝑓(𝑥 𝑖). |     |                                                        |     |     |     |     |
| ----------------------- | --- | ------- | --- | ------------------------------------------------------ | --- | --- | --- | --- |
|                         |     | 𝑖 =     |     | requestsmayarriveatdifferenttimes.Anaivebatchingstrat- |     |     |     |     |
egywouldeithermakeearlierrequestswaitforlaterones
2.2 LLMService&AutoregressiveGeneration
ordelaytheincomingrequestsuntilearlieronesfinish,lead-
Oncetrained,LLMsareoftendeployedasaconditionalgen- ingtosignificantqueueingdelays.Second,therequestsmay
erationservice(e.g.,completionAPI[34]orchatbot[19,35]). havevastlydifferentinputandoutputlengths(Fig.11).A
ArequesttoanLLMserviceprovidesalistofinputprompt straightforwardbatchingtechniquewouldpadtheinputs
tokens(𝑥 ,...,𝑥 𝑛),andtheLLMservicegeneratesalistof andoutputsoftherequeststoequalizetheirlengths,wasting
1
| outputtokens(𝑥 | ,...,𝑥 𝑛+𝑇)accordingtoEq.1.Wereferto |     |     |                          |     |     |     |     |
| -------------- | ------------------------------------ | --- | --- | ------------------------ | --- | --- | --- | --- |
|                | 𝑛+1                                  |     |     | GPUcomputationandmemory. |     |     |     |     |
theconcatenationofthepromptandoutputlistsassequence. To address this problem, fine-grained batching mecha-
DuetothedecompositioninEq.1,theLLMcanonlysam- nisms,suchascellularbatching[16]anditeration-levelsched-
pleandgeneratenewtokensonebyone,andthegeneration uling[60],havebeenproposed.Unliketraditionalmethods
processofeachnewtokendependsonalltheprevioustokens thatworkattherequestlevel,thesetechniquesoperateat
inthatsequence,specificallytheirkeyandvaluevectors.In theiterationlevel.Aftereachiteration,completedrequests
thissequentialgenerationprocess,thekeyandvaluevectors areremovedfromthebatch,andnewonesareadded.There-
of existing tokens are often cached for generating future fore, a new request can be processed after waiting for a
tokens,knownasKVcache.NotethattheKVcacheofone singleiteration,notwaitingfortheentirebatchtocomplete.
tokendependsonallitsprevioustokens.Thismeansthatthe Moreover,withspecialGPUkernels,thesetechniqueselim-
KVcacheofthesametokenappearingatdifferentpositions inatetheneedtopadtheinputsandoutputs.Byreducing
inasequencewillbedifferent. thequeueingdelayandtheinefficienciesfrompadding,the
Givenarequestprompt,thegenerationcomputationin fine-grainedbatchingmechanismssignificantlyincreasethe
theLLMservicecanbedecomposedintotwophases: throughputofLLMserving.
613

1 slot for 2 slots future used 1 slot future used
generated token (reserved) External fragmentation (reserved)
Four score and seven years ago our fathersbrought forth <eos> <resv> … <resv> You only live once <eos> <resv> … <resv>
7 KV cache states for 2038 slots never used 3 KV cache states for 507 slots never used
request A’s prompt (internal fragmentation) request B’s prompt (Internal fragmentation)
Request A Request B
current iteration current iteration
Figure3.KVcachememorymanagementinexistingsystems.Threetypesofmemorywastes–reserved,internalfragmentation,
andexternalfragmentation–existthatpreventotherrequestsfromfittingintothememory.Thetokenineachmemoryslot
representsitsKVcache.NotethesametokenscanhavedifferentKVcachewhenatdifferentpositions.
3 MemoryChallengesinLLMServing §6.3)oftheirKVcache,andthesharingpatternevolvesas
thedecodingprocessadvances.
Althoughfine-grainedbatchingreducesthewasteofcom-
Schedulingforunknowninput&outputlengths.The
putingandenablesrequeststobebatchedinamoreflexible
requeststoanLLMserviceexhibitvariabilityintheirinput
way,thenumberofrequeststhatcanbebatchedtogetheris
andoutputlengths.Thisrequiresthememorymanagement
stillconstrainedbyGPUmemorycapacity,particularlythe
systemtoaccommodateawiderangeofpromptlengths.In
spaceallocatedtostoretheKVcache.Inotherwords,the
addition,astheoutputlengthofarequestgrowsatdecoding,
serving system’s throughput is memory-bound. Overcom-
thememoryrequiredforitsKVcachealsoexpandsandmay
ingthismemory-boundrequiresaddressingthefollowing
exhaustavailablememoryforincomingrequestsorongoing
challengesinthememorymanagement:
generationforexistingprompts.Thesystemneedstomake
LargeKVcache.TheKVCachesizegrowsquicklywiththe schedulingdecisions,suchasdeletingorswappingoutthe
numberofrequests.Asanexample,forthe13Bparameter KVcacheofsomerequestsfromGPUmemory.
OPTmodel[62],theKVcacheofasingletokendemands800
KBofspace,calculatedas2(keyandvaluevectors)×5120
3.1 MemoryManagementinExistingSystems
(hidden state size) × 40 (number of layers) × 2 (bytes per
FP16).SinceOPTcangeneratesequencesupto2048tokens,
Sincemostoperatorsincurrentdeeplearningframeworks
thememoryrequiredtostoretheKVcacheofonerequest
[33,39]requiretensorstobestoredincontiguousmemory,
canbeasmuchas1.6GB.ConcurrentGPUshavememory
previous LLM serving systems [31, 60] also store the KV
capacitiesinthetensofGBs.Evenifallavailablememory
cacheofonerequestasacontiguoustensoracrossthediffer-
wasallocatedtoKVcache,onlyafewtensofrequestscould
entpositions.Duetotheunpredictableoutputlengthsfrom
beaccommodated.Moreover,inefficientmemorymanage-
theLLM,theystaticallyallocateachunkofmemoryfora
mentcanfurtherdecreasethebatchsize,asshowninFig.2.
requestbasedontherequest’smaximumpossiblesequence
Additionally,giventhecurrenttrends,theGPU’scomputa-
length,irrespectiveoftheactualinputoreventualoutput
tionspeedgrowsfasterthanthememorycapacity[17].For
lengthoftherequest.
example,fromNVIDIAA100toH100,TheFLOPSincreases
Fig.3illustratestworequests:requestAwith2048max-
bymorethan2x,buttheGPUmemorystaysat80GBmax-
imumpossiblesequencelengthandrequestBwithamax-
imum.Therefore,webelievethememorywillbecomean
imumof512.Thechunkpre-allocationschemeinexisting
increasinglysignificantbottleneck.
systemshasthreeprimarysourcesofmemorywastes:re-
Complexdecodingalgorithms.LLMservicesofferarange served slotsforfuturetokens,internalfragmentationdueto
ofdecodingalgorithmsforuserstoselectfrom,eachwith over-provisioningforpotentialmaximumsequencelengths,
varyingimplicationsformemorymanagementcomplexity. andexternalfragmentationfromthememoryallocatorlike
Forexample,whenusersrequestmultiplerandomsamples thebuddyallocator.Theexternalfragmentationwillnever
fromasingleinputprompt,atypicalusecaseinprogram beusedforgeneratedtokens,whichisknownbeforeserving
suggestion [18], the KV cache of the prompt part, which arequest.Internalfragmentationalsoremainsunused,but
accountsfor12%ofthetotalKVcachememoryinourex- thisisonlyrealizedafterarequesthasfinishedsampling.
periment(§6.3),canbesharedtominimizememoryusage. Theyarebothpurememorywaste.Althoughthereserved
Ontheotherhand,theKVcacheduringtheautoregressive memoryiseventuallyused,reservingthisspacefortheen-
generation phase should remain unshared due to the dif- tirerequest’sduration,especiallywhenthereservedspace
ferentsampleresultsandtheirdependenceoncontextand islarge,occupiesthespacethatcouldotherwisebeusedto
position. The extent of KV cache sharing depends on the processotherrequests.Wevisualizetheaveragepercentage
specificdecodingalgorithmemployed.Inmoresophisticated ofmemorywastesinourexperimentsinFig.2,revealing
algorithmslikebeamsearch[49],differentrequestbeams thattheactualeffectivememoryinprevioussystemscanbe
can share larger portions (up to 55% memory saving, see aslowas20.4%.
614

|     |     |     | Worker 0 |     |     |     |     |     |     | Key and value vectors |     |     |
| --- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --------------------- | --- | --- |
Scheduler
|     |     |     | Cache  | Model   |     |     |     |     | Block 1 years | ago our | fathers |     |
| --- | --- | --- | ------ | ------- | --- | --- | --- | --- | ------------- | ------- | ------- | --- |
|     |     |     | Engine | Shard 0 |     |     |     |     |               |         |         |     |
Worker 1
|     | KV Cache Manager |     |        |         |     | Query  |       |     | Block 2 brought | forth |     |     |
| --- | ---------------- | --- | ------ | ------- | --- | ------ | ----- | --- | --------------- | ----- | --- | --- |
|     |                  |     |        |         |     | vector | forth |     |                 |       |     |     |
|     |                  |     | Cache  | Model   |     |        |       |     |                 |       |     |     |
|     |                  |     | Engine | Shard 1 |     |        |       |     |                 |       |     |     |
…
Block tables
|     |     |     |     |     |     |     |     |     | Block 0 Four | score and | seven |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------ | --------- | ----- | --- |
Worker N - 1
CPU Block  GPU Block  Cache Model Figure 5. Illustration of the PagedAttention algorithm,
|     | Allocator | Allocator                   | Engine | Shard N - 1 |                                  |     |           |     |            |         |            |     |
| --- | --------- | --------------------------- | ------ | ----------- | -------------------------------- | --- | --------- | --- | ---------- | ------- | ---------- | --- |
|     |           |                             |        |             | where                            | the | attention | key | and values | vectors | are stored | as  |
|     |           | Figure4.vLLMsystemoverview. |        |             | non-contiguousblocksinthememory. |     |           |     |            |         |            |     |
|     |           |                             |        |             | blocksize(𝐵).Denotethekeyblock𝐾  |     |           |     |            | (𝑘      | ,...,𝑘     |     |
Althoughcompaction[54]hasbeenproposedasapoten- 𝑗 = (𝑗−1)𝐵+1 𝑗𝐵)
tialsolutiontofragmentation,performingcompactionina andvalueblock𝑉 = (𝑣 ,...,𝑣 𝑗𝐵).Theattentioncom-
|     |     |     |     |     |     |     |     | 𝑗 (𝑗−1)𝐵+1 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- |
performance-sensitive LLM serving system is impractical putationinEq.4canbetransformedintothefollowingblock-
due to the massive KV cache. Even with compaction, the wisecomputation:
√
p r e - a l l o c a t e d c h u n k s p ac e f or e a ch r eq u e s tp r e v e n t s m e m o r y ⌈ 𝑖 / 𝐵 ⌉
|     |     |     |     |     |     |     |     | e x p ( 𝑞 ⊤ | 𝐾 𝑗/ 𝑑 ) | ∑︁  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | -------- | --- | --- | --- |
s h a r i n g s p e c ifi c t o d e c o d in g a lg o rit h m s i n e x i st i n g m e m o r y 𝐴 = 𝑖 , 𝑜 = 𝑉 𝐴 ⊤ , (4)
|     |     |     |     |     |     | 𝑖𝑗  | 𝑖/  | 𝐵   | √   | 𝑖   | 𝑗 𝑖 𝑗 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
m a n a g e m e n t s y s t e m s . (cid:205) ⌈ ⌉ e x p ( 𝑞 ⊤ 𝐾 1/ 𝑑)
|     |        |     |     |     |             |     | 𝑡 =          | 1   | 𝑖 𝑡                         | 𝑗   | = 1 |     |
| --- | ------ | --- | --- | --- | ----------- | --- | ------------ | --- | --------------------------- | --- | --- | --- |
|     |        |     |     |     | where𝐴      |     | (𝑎           |     | ,...,𝑎                      |     |     |     |
| 4   | Method |     |     |     |             | 𝑖𝑗  | = 𝑖,(𝑗−1)𝐵+1 |     | 𝑖,𝑗𝐵)istherowvectorofatten- |     |     |     |
|     |        |     |     |     | tionscoreon |     | 𝑗-thKVblock. |     |                             |     |     |     |
Inthiswork,wedevelopanewattentionalgorithm,Page-
|     |     |     |     |     | During |     | the attention |     | computation, | the PagedAttention |     |     |
| --- | --- | --- | --- | --- | ------ | --- | ------------- | --- | ------------ | ------------------ | --- | --- |
dAttention,andbuildanLLMservingengine,vLLM,totackle
kernelidentifiesandfetchesdifferentKVblocksseparately.
thechallengesoutlinedin§3.ThearchitectureofvLLMis
WeshowanexampleofPagedAttentioninFig.5:Thekey
| shown | in  | Fig. 4. vLLM adopts | a centralized | scheduler to |     |       |         |            |        |       |             |     |
| ----- | --- | ------------------- | ------------- | ------------ | --- | ----- | ------- | ---------- | ------ | ----- | ----------- | --- |
|       |     |                     |               |              | and | value | vectors | are spread | across | three | blocks, and | the |
coordinatetheexecutionofdistributedGPUworkers.The
threeblocksarenotcontiguousonthephysicalmemory.At
| KVcachemanager |     | effectivelymanagestheKVcacheina |     |     |     |     |     |     |     |     |     |     |
| -------------- | --- | ------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
eachtime,thekernelmultipliesthequeryvector𝑞
pagedfashion,enabledbyPagedAttention.Specifically,the 𝑖 ofthe
|     |     |     |     |     | querytoken(“forth”)andthekeyvectors𝐾 |     |     |     |     | 𝑗   | inablock(e.g., |     |
| --- | --- | --- | --- | --- | ------------------------------------ | --- | --- | --- | --- | --- | -------------- | --- |
KVcachemanagermanagesthephysicalKVcachememory
keyvectorsof“Fourscoreandseven”forblock0)tocompute
ontheGPUworkersthroughtheinstructionssentbythe
|     |     |     |     |     | theattentionscore𝐴 |     |     | ,andlatermultiplies𝐴 |     |     |                |     |
| --- | --- | --- | --- | --- | ------------------ | --- | --- | -------------------- | --- | --- | -------------- | --- |
|     |     |     |     |     |                    |     |     | 𝑖𝑗                   |     |     | 𝑖𝑗withthevalue |     |
centralizedscheduler.
|     |                                                  |     |     |     | vectors𝑉 |     | inablocktoderivethefinalattentionoutput𝑜 |     |     |     |     | .   |
| --- | ------------------------------------------------ | --- | --- | --- | -------- | --- | ---------------------------------------- | --- | --- | --- | --- | --- |
|     | Next,WedescribethePagedAttentionalgorithmin§4.1. |     |     |     |          | 𝑗   |                                          |     |     |     |     | 𝑖   |
Withthat,weshowthedesignoftheKVcachemanagerin In summary, the PagedAttention algorithm allows the
KVblockstobestoredinnon-contiguousphysicalmemory,
§4.2andhowitfacilitatesPagedAttentionin§4.3,respec-
whichenablesmoreflexiblepagedmemorymanagementin
tively.Then,weshowhowthisdesignfacilitateseffective
vLLM.
memorymanagementforvariousdecodingmethods(§4.4)
andhandlesthevariablelengthinputandoutputsequences 4.2 KVCacheManager
| (§4.5). | Finally, | we show how | the system | design of vLLM |     |     |     |     |     |     |     |     |
| ------- | -------- | ----------- | ---------- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
ThekeyideabehindvLLM’smemorymanagerisanalogous
worksinadistributedsetting(§4.6).
|     |     |     |     |     | tothevirtualmemory |     |     | [25]inoperatingsystems.OSparti- |     |     |     |     |
| --- | --- | --- | --- | --- | ------------------ | --- | --- | ------------------------------- | --- | --- | --- | --- |
4.1 PagedAttention tionsmemoryintofixed-sizedpagesandmapsuserprograms’
Toaddressthememorychallengesin§3,weintroducePage- logicalpagestophysicalpages.Contiguouslogicalpagescan
correspondtonon-contiguousphysicalmemorypages,al-
dAttention,anattentionalgorithminspiredbytheclassicidea
lowinguserprogramstoaccessmemoryasthoughitwere
ofpaging[25]inoperatingsystems.Unlikethetraditional
contiguous.Moreover,physicalmemoryspaceneedsnotto
attentionalgorithms,PagedAttentionallowsstoringcontinu-
befullyreservedinadvance,enablingtheOStodynamically
ouskeysandvaluesinnon-contiguousmemoryspace.Specif-
allocatephysicalpagesasneeded.vLLMusestheideasbe-
ically,PagedAttentionpartitionstheKVcacheofeachse-
|     |     |     |     |     | hind | virtual | memory | to  | manage | the KV cache | in an | LLM |
| --- | --- | --- | --- | --- | ---- | ------- | ------ | --- | ------ | ------------ | ----- | --- |
quenceintoKVblocks.Eachblockcontainsthekeyandvalue
|     |     |     |     |     | service. | Enabled |     | by PagedAttention, |     | we organize | the | KV  |
| --- | --- | --- | --- | --- | -------- | ------- | --- | ------------------ | --- | ----------- | --- | --- |
vectorsforafixednumberoftokens,1whichwedenoteasKV
cacheasfixed-sizeKVblocks,likepagesinvirtualmemory.
1InTransformer,eachtokenhasasetofkeyandvaluevectorsacrosslayers Arequest’sKVcacheisrepresentedasaseriesoflogical
andattentionheadswithinalayer.Allthekeyandvaluevectorscanbe KVblocks,filledfromlefttorightasnewtokensandtheirKV
managedtogetherwithinasingleKVblock,orthekeyandvaluevectorsat
cachearegenerated.ThelastKVblock’sunfilledpositions
differentheadsandlayerscaneachhaveaseparateblockandbemanaged
arereservedforfuturegenerations.OnGPUworkers,ablock
inseparateblocktables.Thetwodesignshavenoperformancedifference
andwechoosethesecondoneforeasyimplementation. engine allocates a contiguous chunk of GPU DRAM and
615

Physical KV blocks Physical KV blocks
(on GPU DRAM)
Block 0
Req A uest O Pr u o t m pu p t t s : : “ “ F fa o t u h r e s r c s o ” r → e a “ n b d ro s u e g v h e t” n → ye … ars ago our” B B l l o o c c k k 0 1 1years 1ago 1our 2fathers
Logic
R
a
e
l
q
K
A u
V
es
b
t
locks
B
B
l
l
o
o
c
c
k
k
1
2
ye
o
a
f
rs
ti
a
m
g
e
o
s
our fathers
Logic
R
a
e
l
q
K
B u
V
es
b
t
locks
Logical KV blocks Block 2 Block 0 Four score and seven Block 3 brought Block 0 It was the best
B B l l o o c c k k 0 1 1 1y F e o a u r r s 1 1 s a c g o o re 1 1 a o n u d r f 1 2 s a e th v e e r n s 1 1 Phy n s u 1 i B c m 7 a l b o l e b c r lo k c k T ab # l 1 e fi 4 lled 1 3 B B l l o o c c k k 3 4 b3rought B B l l o o c c k k 1 2 b y ro e u a g rs ht ago our fathers B B l l o o c c k k 4 5 It was the best B B l l o o c c k k 1 2 of times
B B l l o o c c k k 2 3 b3rought 3 1 3 1 3 – 13 3 → 1 – 42 1 B B l l o o c c k k 5 6 Block 3 B B l l o o c c k k 6 7 Four score and seven
Block 8
Block 7 1Four 1score 1and 1seven
Block 8 Figure7.StoringtheKVcacheoftworequestsatthesame
timeinvLLM.
Figure6.BlocktabletranslationinvLLM.
requestsandthelatesttokensforgenerationphaserequests)
dividesitintophysicalKVblocks(thisisalsodoneonCPU
asonesequenceandfeedsitintotheLLM.DuringLLM’s
RAMforswapping;see§4.5).TheKVblockmanager also
computation,vLLMusesthePagedAttentionkerneltoaccess
maintains block tables—the mapping between logical and
thepreviousKVcachestoredintheformoflogicalKVblocks
physicalKVblocksofeachrequest.Eachblocktableentry
andsavesthenewlygeneratedKVcacheintothephysical
recordsthecorrespondingphysicalblocksofalogicalblock
KVblocks.StoringmultipletokenswithinaKVblock(block
andthenumberoffilledpositions.Separatinglogicaland
size>1)enablesthePagedAttentionkerneltoprocessthe
physicalKVblocksallowsvLLMtodynamicallygrowthe
KVcacheacrossmorepositionsinparallel,thusincreasing
KVcachememorywithoutreservingitforallpositionsin
thehardwareutilizationandreducinglatency.However,a
advance,whicheliminatesmostmemorywasteinexisting
largerblocksizealsoincreasesmemoryfragmentation.We
systems,asinFig.2.
studytheeffectofblocksizein§7.2.
4.3 DecodingwithPagedAttentionandvLLM Again,vLLMdynamicallyassignsnewphysicalblocksto
Next,wewalkthroughanexample,asinFig.6,todemon- logicalblocksasmoretokensandtheirKVcachearegener-
stratehowvLLMexecutesPagedAttentionandmanagesthe ated.Asalltheblocksarefilledfromlefttorightandanew
memoryduringthedecodingprocessofasingleinputse- physical block is only allocated when all previous blocks
quence:○1 AsinOS’svirtualmemory,vLLMdoesnotrequire are full, vLLMlimits all the memory wastes fora request
reservingthememoryforthemaximumpossiblegenerated withinoneblock,soitcaneffectivelyutilizeallthememory,
sequencelengthinitially.Instead,itreservesonlythenec- asshowninFig.2.Thisallowsmorerequeststofitintomem-
essaryKVblockstoaccommodatetheKVcachegenerated oryforbatching—henceimprovingthethroughput.Oncea
duringpromptcomputation.Inthiscase,Theprompthas7 requestfinishesitsgeneration,itsKVblockscanbefreedto
tokens,sovLLMmapsthefirst2logicalKVblocks(0and storetheKVcacheofotherrequests.InFig.7,weshowan
1) to 2 physical KV blocks (7 and 1, respectively). In the exampleofvLLMmanagingthememoryfortwosequences.
prefillstep,vLLMgeneratestheKVcacheoftheprompts Thelogicalblocksofthetwosequencesaremappedtodiffer-
andthefirstoutputtokenwithaconventionalself-attention entphysicalblockswithinthespacereservedbytheblock
algorithm(e.g.,[13]).vLLMthenstorestheKVcacheofthe engineinGPUworkers.Theneighboringlogicalblocksof
first4tokensinlogicalblock0andthefollowing3tokens bothsequencesdonotneedtobecontiguousinphysicalGPU
in logical block 1. The remaining slot is reserved for the memoryandthespaceofphysicalblockscanbeeffectively
subsequentautoregressivegenerationphase.○2 Inthefirst utilizedbybothsequences.
autoregressivedecodingstep,vLLMgeneratesthenewtoken
4.4 ApplicationtoOtherDecodingScenarios
withthePagedAttentionalgorithmonphysicalblocks7and
§4.3showshowPagedAttentionandvLLMhandlebasicde-
1.Sinceoneslotremainsavailableinthelastlogicalblock,
codingalgorithms,suchasgreedydecodingandsampling,
thenewlygeneratedKVcacheisstoredthere,andtheblock
thattakeoneuserpromptasinputandgenerateasingleout-
table’s#filledrecordisupdated.○3 Attheseconddecoding
putsequence.InmanysuccessfulLLMapplications[18,34],
step,asthelastlogicalblockisfull,vLLMstoresthenewly
anLLMservicemustoffermorecomplexdecodingscenarios
generatedKVcacheinanewlogicalblock;vLLMallocatesa
thatexhibitcomplexaccessingpatternsandmoreopportuni-
newphysicalblock(physicalblock3)foritandstoresthis
tiesformemorysharing.Weshowthegeneralapplicability
mappingintheblocktable.
ofvLLMontheminthissection.
Globally,foreachdecodingiteration,vLLMfirstselects
a set of candidate sequences for batching (more in §4.5), Parallelsampling.InLLM-basedprogramassistants[6,18],
and allocates the physical blocks for the newly required anLLMgeneratesmultiplesampledoutputsforasinglein-
logicalblocks.Then,vLLMconcatenatesalltheinputtokens putprompt;userscanchooseafavoriteoutputfromvarious
of the current iteration (i.e., all tokens for prompt phase candidates.Sofarwehaveimplicitlyassumedthatarequest
616

Physical KV blocks
Sample Block 0 Ref count: 2 → 1 Sample Beam candidate 0 Block 5 Block 9
A1 Block 1 years ago our mothers A2
Logical KV blocks Block 2Copy-on-write Logical KV blocks Beam candidate 1 Block 0 Block 1 Block 3 Block 6 Block 10
Block 0 Four score and seven Block 3 years ago our fathers Block 0 Four score and seven
Block 1 years ago our fathers Block 4 Block 1 years ago our mothers Beam candidate 2 Block 7 Block 11
Block 5
Beam candidate 3 Block 2 Block 4 Block 8 Block 12
Block 6
Block 7 Four score and seven
Figure9.Beamsearchexample.
Block 8
Figure8.Parallelsamplingexample. samplespace.Thealgorithmreliesonthebeamwidth pa-
rameter𝑘,whichdeterminesthenumberoftopcandidates
generatesasinglesequence.Intheremainderofthispaper, retained at every step. During decoding, beam search ex-
weassumethemoregeneralcaseinwhicharequestgener- pandseachcandidatesequenceinthebeambyconsidering
atesmultiplesequences.Inparallelsampling,onerequest allpossibletokens,computestheirrespectiveprobabilitiesus-
includesmultiplesamplessharingthesameinputprompt, ingtheLLM,andretainsthetop-𝑘 mostprobablesequences
allowingtheKVcacheoftheprompttobesharedaswell.Via outof𝑘 ·|𝑉|candidates,where|𝑉|isthevocabularysize.
itsPagedAttentionandpagedmemorymanagement,vLLM Unlikeparalleldecoding,beamsearchfacilitiessharing
canrealizethissharingeasilyandsavememory. notonlytheinitialpromptblocksbutalsootherblocksacross
Fig.8showsanexampleofparalleldecodingfortwoout- differentcandidates,andthesharingpatternsdynamically
puts. Since both outputs share the same prompt, we only changeasthedecodingprocessadvances,similartothepro-
reservespaceforonecopyoftheprompt’sstateattheprompt cesstreeintheOScreatedbycompoundforks.Fig.9shows
phase;thelogicalblocksforthepromptsofbothsequences how vLLM manages the KV blocks for a beam search ex-
aremappedtothesamephysicalblocks:thelogicalblock0 ample with𝑘 = 4. Prior to the iteration illustrated as the
and1ofbothsequencesaremappedtophysicalblocks7and dotted line, each candidate sequence has used 4 full logi-
1,respectively.Sinceasinglephysicalblockcanbemapped calblocks.Allbeamcandidatessharethefirstblock0(i.e.,
tomultiplelogicalblocks,weintroduceareferencecount for prompt).Candidate3digressesfromothersfromthesecond
each physical block. In this case, the reference counts for block.Candidates0-2sharethefirst3blocksanddivergeat
physicalblocks7and1areboth2.Atthegenerationphase, thefourthblock.Atsubsequentiterations,thetop-4prob-
the two outputs sample different output tokens and need able candidates all originate from candidates 1 and 2. As
separatestorageforKVcache.vLLMimplementsacopy-on- the original candidates 0 and 3 are no longer among the
writemechanismattheblockgranularityforthephysical topcandidates,theirlogicalblocksarefreed,andtherefer-
blocksthatneedmodificationbymultiplesequences,similar encecountsofcorrespondingphysicalblocksarereduced.
tothecopy-on-writetechniqueinOSvirtualmemory(e.g., vLLMfreesallphysicalblockswhosereferencecountsreach
whenforkingaprocess).Specifically,inFig.8,whensample 0(blocks2,4,5,8).Then,vLLMallocatesnewphysicalblocks
A1needstowritetoitslastlogicalblock(logicalblock1), (blocks9-12)tostorethenewKVcachefromthenewcan-
vLLMrecognizesthatthereferencecountofthecorrespond- didates.Now,allcandidatesshareblocks0,1,3;candidates
ing physical block (physical block 1) is greater than 1; it 0and1shareblock6,andcandidates2and3furthershare
allocatesanewphysicalblock(physicalblock3),instructs block7.
theblockenginetocopytheinformationfromphysicalblock PreviousLLMservingsystemsrequirefrequentmemory
1,anddecreasesthereferencecountto1.Next,whensample copiesoftheKVcacheacrossthebeamcandidates.Forexam-
A2writestophysicalblock1,thereferencecountisalready ple,inthecaseshowninFig.9,afterthedottedline,candidate
reducedto1;thusA2directlywritesitsnewlygeneratedKV 3wouldneedtocopyalargeportionofcandidate2’sKV
cachetophysicalblock1. cachetocontinuegeneration.Thisfrequentmemorycopy
In summary, vLLM enables the sharing of most of the overheadissignificantlyreducedbyvLLM’sphysicalblock
spaceusedtostoretheprompts’KVcacheacrossmultiple sharing.InvLLM,mostblocksofdifferentbeamcandidates
outputsamples,withtheexceptionofthefinallogicalblock, canbeshared.Thecopy-on-writemechanismisappliedonly
whichismanagedbyacopy-on-writemechanism.Bysharing whenthenewlygeneratedtokensarewithinanoldshared
physicalblocksacrossmultiplesamples,memoryusagecan block,asinparalleldecoding.Thisinvolvesonlycopying
begreatlyreduced,especiallyforlonginputprompts. oneblockofdata.
Beamsearch.InLLMtaskslikemachinetranslation[59], Sharedprefix.Commonly,theLLMuserprovidesa(long)
theusersexpectthetop-𝑘 mostappropriatetranslationsout- descriptionofthetaskincludinginstructionsandexample
putbytheLLM.Beamsearch[49]iswidelyusedtodecode inputsandoutputs,alsoknownassystemprompt [36].The
themostprobableoutputsequencefromanLLM,asitmiti- descriptionisconcatenatedwiththeactualtaskinputtoform
gatesthecomputationalcomplexityoffullytraversingthe thepromptoftherequest.TheLLMgeneratesoutputsbased
617

Sequence A Sequence B context:(1)Whichblocksshoulditevict?(2)Howtorecover
|     |     | Prompt |     |     | Prompt |     |     |     |     |     |     |     |
| --- | --- | ------ | --- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
evictedblocksifneededagain?Typically,evictionpolicies
|     | Translate English to French: |                                |                 | Translate English to French: |                                  |     |     |     |     |     |     |     |
| --- | ---------------------------- | ------------------------------ | --------------- | ---------------------------- | -------------------------------- | --- | --- | --- | --- | --- | --- | --- |
|     | “ s e                        | a   o tt e r”  = >  “ lo u tre |   d e   m e r ” | “ s e a   o tt e r”          |  = >  “ lo u tre   d e   m e r ” |     |     |     |     |     |     |     |
Shared prefix “ p e p p e r m in t”  = >   “m e n t h e  p o i vrée” “ p e p p e r m in t”  = >   “m e n t h e  p o i vrée” useheuristicstopredictwhichblockwillbeaccessedfur-
|     | “plush girafe” => “girafe en peluche” |     |     | “plush girafe” => “girafe en peluche” |     |     |     |     |     |     |     |     |
| --- | ------------------------------------- | --- | --- | ------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
thestinthefutureandevictthatblock.Sinceinourcasewe
| Task input | “cheese” => |     |     | “I love you” => |     |     |     |     |     |     |     |     |
| ---------- | ----------- | --- | --- | --------------- | --- | --- | --- | --- | --- | --- | --- | --- |
knowthatallblocksofasequenceareaccessedtogether,we
|     |     | Sequence A |     |     | Sequence B |     |     |     |     |     |     |     |
| --- | --- | ---------- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
|     |     | LLM output |     |     | LLM output |     |     |     |     |     |     |     |
implementanall-or-nothingevictionpolicy,i.e.,eitherevict
| Task output | “fromage” |     |     | “Je t’amie” |     |     |     |     |     |     |     |     |
| ----------- | --------- | --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
allornoneoftheblocksofasequence.Furthermore,multi-
Figure10.Sharedpromptexampleformachinetranslation. plesequenceswithinonerequest(e.g.,beamcandidatesin
Theexamplesareadoptedfrom[5]. onebeamsearchrequest)aregang-scheduledasasequence
group.Thesequenceswithinonesequencegrouparealways
onthefullprompt.Fig.10showsanexample.Moreover,the
preemptedorrescheduledtogetherduetopotentialmemory
sharedprefixcanbefurthertuned,viapromptengineering, sharingacrossthosesequences.Toanswerthesecondques-
toimprovetheaccuracyofthedownstreamtasks[26,27].
|     |     |     |     |     |     |     | tion of how | to recover | an evicted | block, | we consider | two |
| --- | --- | --- | --- | --- | --- | --- | ----------- | ---------- | ---------- | ------ | ----------- | --- |
Forthistypeofapplication,manyuserpromptssharea
techniques:
prefix,thustheLLMserviceprovidercanstoretheKVcache
Swapping.Thisistheclassictechniqueusedbymostvirtual
oftheprefixinadvancetoreducetheredundantcomputa-
memoryimplementationswhichcopytheevictedpagestoa
tionspentontheprefix.InvLLM,thiscanbeconveniently
swapspaceonthedisk.Inourcase,wecopyevictedblocksto
achievedbyreservingasetofphysicalblocksforasetof
theCPUmemory.AsshowninFig.4,besidestheGPUblock
predefinedsharedprefixesbytheLLMserviceprovider,as
allocator,vLLMincludesaCPUblockallocatortomanage
howOShandlessharedlibraryacrossprocesses.Auserin-
|     |     |     |     |     |     |     | the physical | blocks swapped |     | to CPU | RAM. When | vLLM |
| --- | --- | --- | --- | --- | --- | --- | ------------ | -------------- | --- | ------ | --------- | ---- |
putpromptwiththesharedprefixcansimplymapitslogi-
exhaustsfreephysicalblocksfornewtokens,itselectsaset
calblockstothecachedphysicalblocks(withthelastblock
ofsequencestoevictandtransfertheirKVcachetotheCPU.
markedcopy-on-write).Thepromptphasecomputationonly
|     |     |     |     |     |     |     | Once it | preempts a sequence |     | and evicts | its blocks, | vLLM |
| --- | --- | --- | --- | --- | --- | --- | ------- | ------------------- | --- | ---------- | ----------- | ---- |
needstoexecuteontheuser’staskinput.
stopsacceptingnewrequestsuntilallpreemptedsequences
Mixed decoding methods. The decoding methods dis- arecompleted.Oncearequestcompletes,itsblocksarefreed
cussedearlierexhibitdiversememorysharingandaccess- frommemory,andtheblocksofapreemptedsequenceare
ingpatterns.Nonetheless,vLLMfacilitatesthesimultane-
broughtbackintocontinuetheprocessingofthatsequence.
ousprocessingofrequestswithdifferentdecodingprefer- Notethatwiththisdesign,thenumberofblocksswappedto
| ences,whichexistingsystemscannot |     |     |     | efficientlydo.Thisis |     |     |     |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | -------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
theCPURAMneverexceedsthenumberoftotalphysical
because vLLM conceals the complex memory sharing be- blocksintheGPURAM,sotheswapspaceontheCPURAM
tweendifferentsequencesviaacommonmappinglayerthat isboundedbytheGPUmemoryallocatedfortheKVcache.
| translates | logical | blocks | to physical | blocks. | The LLM | and |     |     |     |     |     |     |
| ---------- | ------- | ------ | ----------- | ------- | ------- | --- | --- | --- | --- | --- | --- | --- |
Recomputation.Inthiscase,wesimplyrecomputetheKV
| its execution |     | kernel only | see a | list of physical | block | IDs |     |     |     |     |     |     |
| ------------- | --- | ----------- | ----- | ---------------- | ----- | --- | --- | --- | --- | --- | --- | --- |
cachewhenthepreemptedsequencesarerescheduled.Note
foreachsequenceanddonotneedtohandlesharingpat-
thatrecomputationlatencycanbesignificantlylowerthan
ternsacrosssequences.Comparedtoexistingsystems,this
|     |     |     |     |     |     |     | the original | latency, as | the tokens | generated | at  | decoding |
| --- | --- | --- | --- | --- | --- | --- | ------------ | ----------- | ---------- | --------- | --- | -------- |
approachbroadensthebatchingopportunitiesforrequests
canbeconcatenatedwiththeoriginaluserpromptasanew
withdifferentsamplingrequirements,ultimatelyincreasing
prompt—theirKVcacheatallpositionscanbegeneratedin
thesystem’soverallthroughput.
onepromptphaseiteration.
4.5 SchedulingandPreemption Theperformancesofswappingandrecomputationdepend
onthebandwidthbetweenCPURAMandGPUmemoryand
| When | the request | traffic | surpasses | the system’s | capacity, |     |     |     |     |     |     |     |
| ---- | ----------- | ------- | --------- | ------------ | --------- | --- | --- | --- | --- | --- | --- | --- |
thecomputationpoweroftheGPU.Weexaminethespeeds
vLLMmustprioritizeasubsetofrequests.InvLLM,weadopt
ofswappingandrecomputationin§7.3.
| the first-come-first-serve |     |     | (FCFS) | scheduling | policy | for all |     |     |     |     |     |     |
| -------------------------- | --- | --- | ------ | ---------- | ------ | ------- | --- | --- | --- | --- | --- | --- |
requests,ensuringfairnessandpreventingstarvation.When
|     |     |     |     |     |     |     | 4.6 DistributedExecution |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------------------------ | --- | --- | --- | --- | --- |
vLLMneedstopreemptrequests,itensuresthattheearliest
arrivedrequestsareservedfirstandthelatestrequestsare ManyLLMshaveparametersizesexceedingthecapacityofa
preemptedfirst. singleGPU[5,9].Therefore,itisnecessarytopartitionthem
LLMservicesfaceauniquechallenge:theinputprompts acrossdistributedGPUsandexecutetheminamodelparallel
foranLLMcanvarysignificantlyinlength,andtheresulting fashion[28,63].Thiscallsforamemorymanagercapableof
outputlengthsarenotknownapriori,contingentonboth handlingdistributedmemory.vLLMiseffectiveindistributed
theinputpromptandthemodel.Asthenumberofrequests settingsbysupportingthewidelyusedMegatron-LMstyle
andtheiroutputsgrow,vLLMcanrunoutoftheGPU’sphys- tensormodelparallelismstrategyonTransformers[47].This
ical blocks to store the newly generated KV cache. There strategyadherestoanSPMD(SingleProgramMultipleData)
aretwoclassicquestionsthatvLLMneedstoanswerinthis executionschedule,whereinthelinearlayersarepartitioned
618

| Table1.Modelsizesandserverconfigurations. |            |        |                 |             |     | 1e−2    |                       |      | 1e−2    |                      |           |
| ----------------------------------------- | ---------- | ------ | --------------- | ----------- | --- | ------- | --------------------- | ---- | ------- | -------------------- | --------- |
|                                           |            |        |                 |             |     | 2.0     |                       |      | 8       |                      |           |
|                                           |            |        |                 |             |     |         | Input (mean: 161.31)  |      |         | Input (mean: 19.31)  |           |
| Modelsize                                 |            | 13B    | 66B             | 175B        |     |         |                       |      |         |                      |           |
|                                           |            |        |                 |             |     | 1.5     | Output (mean: 337.99) |      | 6       | Output (mean: 58.45) |           |
| GPUs                                      |            | A100   | 4×A100          | 8×A100-80GB |     | ytisneD |                       |      | ytisneD |                      |           |
|                                           |            |        |                 |             |     | 1.0     |                       |      | 4       |                      |           |
| TotalGPUmemory                            |            | 40GB   | 160GB           | 640GB       |     |         |                       |      |         |                      |           |
| Parametersize                             |            | 26GB   | 132GB           | 346GB       |     | 0.5     |                       |      | 2       |                      |           |
| MemoryforKVcache                          |            | 12GB   | 21GB            | 264GB       |     | 0.0     |                       |      | 0       |                      |           |
|                                           |            |        |                 |             |     | 0       | 500 1000              | 1500 | 2000 0  | 500 1000             | 1500 2000 |
| Max.#KVcacheslots                         |            | 15.7K  | 9.7K            | 60.1K       |     |         | # Tokens              |      |         | # Tokens             |           |
|                                           |            |        |                 |             |     |         | (a)ShareGPT           |      |         | (b)Alpaca            |           |
| to perform                                | block-wise | matrix | multiplication, | and the     | the |         |                       |      |         |                      |           |
Figure11.Inputandoutputlengthdistributionsofthe(a)
GPUsconstantlysynchronizeintermediateresultsviaanall-
ShareGPTand(b)Alpacadatasets.
reduceoperation.Specifically,theattentionoperatorissplit
ontheattentionheaddimension,eachSPMDprocesstakes PyTorch[39]andTransformers[58].WeuseNCCL[32]for
careofasubsetofattentionheadsinmulti-headattention.
tensorcommunicationacrossthedistributedGPUworkers.
Weobservethatevenwithmodelparallelexecution,each
|     |     |     |     |     |     | 5.1 Kernel-levelOptimization |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ---------------------------- | --- | --- | --- | --- | --- |
modelshardstillprocessesthesamesetofinputtokens,thus
requiringtheKVCacheforthesamepositions.Therefore,
SincePagedAttentionintroducesmemoryaccesspatterns
vLLMfeaturesasingleKVcachemanagerwithinthecen- thatarenotefficientlysupportedbyexistingsystems,we
tralizedscheduler,asinFig.4.DifferentGPUworkersshare developseveralGPUkernelsforoptimizingit.(1)Fusedre-
themanager,aswellasthemappingfromlogicalblocksto
shapeandblockwrite.IneveryTransformerlayer,thenew
physicalblocks.ThiscommonmappingallowsGPUworkers KVcachearesplitintoblocks,reshapedtoamemorylayout
toexecutethemodelwiththephysicalblocksprovidedby optimizedforblockread,thensavedatpositionsspecified
theschedulerforeachinputrequest.AlthougheachGPU bytheblocktable.Tominimizekernellaunchoverheads,we
workerhasthesamephysicalblockIDs,aworkeronlystores fusethemintoasinglekernel.(2)Fusingblockreadandatten-
aportionoftheKVcacheforitscorrespondingattention
tion.WeadapttheattentionkernelinFasterTransformer[31]
| heads. |     |     |     |     |     | toreadKVcacheaccordingtotheblocktableandperform |     |     |     |     |     |
| ------ | --- | --- | --- | --- | --- | ----------------------------------------------- | --- | --- | --- | --- | --- |
Ineachstep,theschedulerfirstpreparesthemessagewith attentionoperationsonthefly.Toensurecoalescedmemory
inputtokenIDsforeachrequestinthebatch,aswellasthe
|     |     |     |     |     |     | access, we | assign | a GPU | warp to read | each | block. More- |
| --- | --- | --- | --- | --- | --- | ---------- | ------ | ----- | ------------ | ---- | ------------ |
blocktableforeachrequest.Next,theschedulerbroadcasts over,weaddsupportforvariablesequencelengthswithina
thiscontrolmessagetotheGPUworkers.Then,theGPU
requestbatch.(3)Fusedblockcopy.Blockcopyoperations,
workersstarttoexecutethemodelwiththeinputtokenIDs. issued by the copy-on-write mechanism, may operate on
Intheattentionlayers,theGPUworkersreadtheKVcache discontinuousblocks.Thiscanleadtonumerousinvocations
accordingtotheblocktableinthecontrolmessage.During
|     |     |     |     |     |     | of small | data movements |     | if we use | the cudaMemcpyAsync |     |
| --- | --- | --- | --- | --- | --- | -------- | -------------- | --- | --------- | ------------------- | --- |
execution,theGPUworkerssynchronizetheintermediate API.Tomitigatetheoverhead,weimplementakernelthat
resultswiththeall-reducecommunicationprimitivewithout
batchesthecopyoperationsfordifferentblocksintoasingle
| thecoordinationofthescheduler,asin[47].Intheend,the |     |     |     |     |     | kernellaunch. |     |     |     |     |     |
| --------------------------------------------------- | --- | --- | --- | --- | --- | ------------- | --- | --- | --- | --- | --- |
GPUworkerssendthesampledtokensofthisiterationback
|                   |     |          |     |                |      | 5.2 SupportingVariousDecodingAlgorithms |     |     |     |     |     |
| ----------------- | --- | -------- | --- | -------------- | ---- | --------------------------------------- | --- | --- | --- | --- | --- |
| to the scheduler. | In  | summary, | GPU | workers do not | need |                                         |     |     |     |     |     |
tosynchronizeonmemorymanagementastheyonlyneed vLLMimplementsvariousdecodingalgorithmsusingthree
toreceiveallthememorymanagementinformationatthe key methods: fork, append, and free. The fork method
createsanewsequencefromanexistingone.Theappend
| beginning | of each | decoding | iteration | along with the | step |                                                 |         |     |           |               |           |
| --------- | ------- | -------- | --------- | -------------- | ---- | ----------------------------------------------- | ------- | --- | --------- | ------------- | --------- |
| inputs.   |         |          |           |                |      | methodappendsanewtokentothesequence.Finally,the |         |     |           |               |           |
|           |         |          |           |                |      | free method                                     | deletes | the | sequence. | For instance, | in paral- |
5 Implementation
lelsampling,vLLMcreatesmultipleoutputsequencesfrom
vLLMisanend-to-endservingsystemwithaFastAPI[15] the single input sequence using the fork method. It then
frontendandaGPU-basedinferenceengine.Thefrontend addsnewtokenstothesesequencesineveryiterationwith
| extends | the OpenAI | API [34] | interface, | allowing users | to  |     |     |     |     |     |     |
| ------- | ---------- | -------- | ---------- | -------------- | --- | --- | --- | --- | --- | --- | --- |
append,anddeletessequencesthatmeetastoppingcondi-
customize sampling parameters for each request, such as tionusingfree.Thesamestrategyisalsoappliedinbeam
themaximumsequencelengthandthebeamwidth𝑘.The
searchandprefixsharingbyvLLM.Webelievefuturedecod-
vLLMengineiswrittenin8.5KlinesofPythonand2Klinesof ingalgorithmscanalsobesupportedbycombiningthese
| C++/CUDAcode.Wedevelopcontrol-relatedcomponentsin- |     |     |     |     |     | methods. |     |     |     |     |     |
| -------------------------------------------------- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- |
cludingtheschedulerandtheblockmanagerinPythonwhile
|     |     |     |     |     |     | 6 Evaluation |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------------ | --- | --- | --- | --- | --- |
developingcustomCUDAkernelsforkeyoperationssuchas
PagedAttention.Forthemodelexecutor,weimplementpop- Inthissection,weevaluatetheperformanceofvLLMunder
ularLLMssuchasGPT[5],OPT[62],andLLaMA[52]using avarietyofworkloads.
619

ycnetal dezilamroN FasterTransformer Orca (Max) Orca (Pow2) Orca (Oracle) vLLM
| 1.0 |     |     | 1.0 |     | 1.0 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
)nekot/s(
| 0.5 |     |     | 0.5 |     | 0.5 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0.0 |     |     | 0.0 |     | 0.0 |     |     |
0.0 0.5 1.0 1.5 2.0 0.0 0.2 0.4 0.6 0.8 1.0 0.0 0.5 1.0 1.5 2.0 2.5
Request rate (req/s) Request rate (req/s) Request rate (req/s)
(a) OPT-13B, 1 GPU, ShareGPT (b) OPT-66B, 4 GPUs, ShareGPT (c) OPT-175B, 8 GPUs, ShareGPT
ycnetal dezilamroN
| 1.0 |     |     | 1.0 |     | 1.0 |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- |
)nekot/s(
| 0.5  |     |     | 0.5 |       | 0.5  |      |       |
| ---- | --- | --- | --- | ----- | ---- | ---- | ----- |
| 0.0  |     |     | 0.0 |       | 0.0  |      |       |
| 0 10 | 20  | 30  | 0 5 | 10 15 | 20 0 | 5 10 | 15 20 |
Request rate (req/s) Request rate (req/s) Request rate (req/s)
(d) OPT-13B, 1 GPU, Alpaca (e) OPT-66B, 4 GPUs, Alpaca (f) OPT-175B, 8 GPUs, Alpaca
Figure12.SinglesequencegenerationwithOPTmodelsontheShareGPTandAlpacadataset
| 35  |       | 150 |        | AsFasterTransformerdoesnothaveitsownscheduler,we |     |     |     |
| --- | ----- | --- | ------ | ------------------------------------------------ | --- | --- | --- |
|     | 30.42 |     | 132.44 |                                                  |     |     |     |
stseuqer dehctaB # 30 stseuqer dehctaB # 125 implement a custom scheduler with a dynamic batching
| 25  |     | 100 |     | mechanismsimilartotheexistingservingsystemssuchas |     |     |     |
| --- | --- | --- | --- | ------------------------------------------------- | --- | --- | --- |
20
|          |     | 75       | 72.75 | Triton[30].Specifically,wesetamaximumbatchsize𝐵as  |     |     |     |
| -------- | --- | -------- | ----- | -------------------------------------------------- | --- | --- | --- |
| 15 13.62 |     |          |       |                                                    |     |     |     |
| 9.81     |     | 50 43.24 |       |                                                    |     |     |     |
| 10 7.00  |     |          |       | largeaspossibleforeachexperiment,accordingtotheGPU |     |     |     |
25
| 5              |      | 7.00      |           | memorycapacity.Theschedulertakesupto𝐵 |     |     |          |
| -------------- | ---- | --------- | --------- | ------------------------------------- | --- | --- | -------- |
| 0              |      | 0         |           |                                       |     |     | numberof |
| Orca Orca Orca | vLLM | Orca Orca | Orca vLLM |                                       |     |     |          |
(Max) (Pow2) (Oracle) (Max) (Pow2) (Oracle) earliestarrivedrequestsandsendsthebatchtoFasterTrans-
| (a)ShareGPT |     | (b)Alpaca |     | formerforprocessing. |     |     |     |
| ----------- | --- | --------- | --- | -------------------- | --- | --- | --- |
Figure13.Averagenumberofbatchedrequestswhenserv-
Baseline2:Orca.Orca[60]isastate-of-the-artLLMserving
ing OPT-13B for the ShareGPT (2 reqs/s) and Alpaca (30 systemoptimizedforthroughput.SinceOrcaisnotpublicly
reqs/s)traces. availableforuse,weimplementourownversionofOrca.We
assumeOrcausesthebuddyallocationalgorithmtodeter-
6.1 ExperimentalSetup
minethememoryaddresstostoreKVcache.Weimplement
threeversionsofOrcabasedonhowmuchitover-reserves
Modelandserverconfigurations.WeuseOPT[62]mod-
elswith13B,66B,and175BparametersandLLaMA[52]with thespaceforrequestoutputs:
• Orca(Oracle).Weassumethesystemhastheknowledge
13Bparametersforourevaluation.13Band66Barepopular
sizesforLLMsasshowninanLLMleaderboard[38],while ofthelengthsoftheoutputsthatwillbeactuallygenerated
175BisthesizeofthefamousGPT-3[5]model.Forallof fortherequests.Thisshowstheupper-boundperformance
ofOrca,whichisinfeasibletoachieveinpractice.
ourexperiments,weuseA2instanceswithNVIDIAA100
GPUsonGoogleCloudPlatform.Thedetailedmodelsizes • Orca(Pow2).Weassumethesystemover-reservesthe
spaceforoutputsbyatmost2×.Forexample,ifthetrue
andserverconfigurationsareshowninTable1.
outputlengthis25,itreserves32positionsforoutputs.
Workloads.WesynthesizeworkloadsbasedonShareGPT[51]
• Orca(Max).Weassumethesystemalwaysreservesthe
andAlpaca[50]datasets,whichcontaininputandoutput
spaceuptothemaximumsequencelengthofthemodel,
textsofrealLLMservices.TheShareGPTdatasetisacollec-
i.e.,2048tokens.
tionofuser-sharedconversationswithChatGPT[35].The
AlpacadatasetisaninstructiondatasetgeneratedbyGPT- Keymetrics.Wefocusonservingthroughput.Specifically,
usingtheworkloadswithdifferentrequestrates,wemea-
3.5withself-instruct[57].Wetokenizethedatasetsanduse
theirinputandoutputlengthstosynthesizeclientrequests. surenormalizedlatency ofthesystems,themeanofevery
AsshowninFig.11,theShareGPTdatasethas8.4×longer request’s end-to-end latency divided by its output length,
inputpromptsand5.8×longeroutputsonaveragethanthe asinOrca[60].Ahigh-throughputservingsystemshould
Alpacadataset,withhighervariance.Sincethesedatasetsdo retain low normalized latency against high request rates.
Formostexperiments,weevaluatethesystemswith1-hour
notincludetimestamps,wegeneraterequestarrivaltimes
usingPoissondistributionwithdifferentrequestrates. traces. As an exception, we use 15-minute traces for the
OPT-175Bmodelduetothecostlimit.
Baseline1:FasterTransformer.FasterTransformer[31]is
adistributedinferenceenginehighlyoptimizedforlatency.
620

| ycnetal dezilamroN |     |     | Orca (Max) |     | Orca (Pow2) |     | Orca (Oracle) |     | vLLM |     |     |
| ------------------ | --- | --- | ---------- | --- | ----------- | --- | ------------- | --- | ---- | --- | --- |
|                    | 1.0 |     |            | 1.0 |             |     |               | 1.0 |      |     |     |
)nekot/s(
|     | 0.5 |     |     | 0.5 |     |     |      | 0.5 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
|     | 0.0 |     |     | 0.0 |     |     |      | 0.0 |     |     |     |
|     | 0 5 | 10  | 15  |     | 0 2 | 4 6 | 8 10 |     | 0 2 | 4   | 6   |
Request rate (req/s) Request rate (req/s) Request rate (req/s)
(a) parallel generation (parallel size = 2) (b) parallel generation (parallel size = 4) (c) parallel generation (parallel size = 6)
ycnetal dezilamroN
|     | 1.0 |     |     | 1.0 |     |     |     | 1.0 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
)nekot/s(
|     | 0.5 |     |     | 0.5 |     |     |        | 0.5 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
|     | 0.0 |     |     | 0.0 |     |     |        | 0.0 |     |     |     |
|     | 0 5 | 10  | 15  |     | 0 2 | 4   | 6 8 10 |     | 0 2 | 4   | 6   |
Request rate (req/s) Request rate (req/s) Request rate (req/s)
(d) beam search (beam width = 2) (e) beam search (beam width = 4) (f) beam search (beam width = 6)
Figure14.ParallelgenerationandbeamsearchwithOPT-13BontheAlpacadataset.
| 6.2 | BasicSampling |     |     |     |     | )%( gnivas yromeM | 12   |      | )%( gnivas yromeM |       |       |
| --- | ------------- | --- | --- | --- | --- | ----------------- | ---- | ---- | ----------------- | ----- | ----- |
|     |               |     |     |     |     |                   |      | 9.79 | 60                |       | 55.16 |
|     |               |     |     |     |     |                   | 8.53 |      |                   | 53.13 |       |
8
|     |     |     |     |     |     |     | 6.09 |     | 40  | 37.56 |     |
| --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | ----- | --- |
WeevaluatetheperformanceofvLLMwithbasicsampling
|     |     |     |     |     |     |     | 4   |     | 20  |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
(onesampleperrequest)onthreemodelsandtwodatasets.
|                                                 |            |                 |     |             |          |     | 0                   |     |     | 0             |     |
| ----------------------------------------------- | ---------- | --------------- | --- | ----------- | -------- | --- | ------------------- | --- | --- | ------------- | --- |
| ThefirstrowofFig.12showstheresultsontheShareGPT |            |                 |     |             |          |     | 2 4                 |     | 6   | 2 4           | 6   |
|                                                 |            |                 |     |             |          |     | # Output sequences  |     |     | Beam width    |     |
| dataset.                                        | The curves | illustrate that | as  | the request | rate in- |     |                     |     |     |               |     |
|                                                 |            |                 |     |             |          |     | (a)Parallelsampling |     |     | (b)Beamsearch |     |
creases,thelatencyinitiallyincreasesatagradualpacebut
Figure15.Averageamountofmemorysavingfromsharing
thensuddenlyexplodes.Thiscanbeattributedtothefact
thatwhentherequestratesurpassesthecapacityoftheserv- KVblocks,whenservingOPT-13BfortheAlpacatrace.
ingsystem,thequeuelengthcontinuestogrowinfinitely
andsodoesthelatencyoftherequests. 6.3 ParallelSamplingandBeamSearch
OntheShareGPTdataset,vLLMcansustain1.7×–2.7×
WeevaluatetheeffectivenessofmemorysharinginPage-
higherrequestratescomparedtoOrca(Oracle)and2.7×–8× dAttention with two popular sampling methods: parallel
comparedtoOrca(Max),whilemaintainingsimilarlaten-
samplingandbeamsearch.Inparallelsampling,allparal-
cies.ThisisbecausevLLM’sPagedAttentioncanefficiently lelsequencesinarequestcansharetheKVcacheforthe
managethememoryusageandthusenablebatchingmore prompt.AsshowninthefirstrowofFig.14,withalarger
requeststhanOrca.Forexample,asshowninFig.13a,for numberofsequencestosample,vLLMbringsmoreimprove-
OPT-13BvLLMprocesses2.2×morerequestsatthesame
mentovertheOrcabaselines.Similarly,thesecondrowof
timethanOrca(Oracle)and4.3×morerequeststhanOrca
Fig.14showstheresultsforbeamsearchwithdifferentbeam
(Max).ComparedtoFasterTransformer,vLLMcansustainup widths.Sincebeamsearchallowsformoresharing,vLLM
to22×higherrequestrates,asFasterTransformerdoesnot demonstrates even greater performance benefits. The im-
utilizeafine-grainedschedulingmechanismandinefficiently provementofvLLMoverOrca(Oracle)onOPT-13Bandthe
managesthememorylikeOrca(Max). Alpacadatasetgoesfrom1.3×inbasicsamplingto2.3×in
ThesecondrowofFig.12andFig.13bshowstheresults
beamsearchwithawidthof6.
ontheAlpacadataset,whichfollowsasimilartrendtothe Fig.15plotstheamountofmemorysaving,computedby
ShareGPTdataset.OneexceptionisFig.12(f),wherevLLM’s thenumberofblockswesavedbysharingdividedbythe
advantageoverOrca(Oracle)andOrca(Pow2)islesspro-
numberoftotalblockswithoutsharing.Weshow6.1%-9.8%
nounced.Thisisbecausethemodelandserverconfiguration memorysavingonparallelsamplingand37.6%-55.2%on
forOPT-175B(Table1)allowsforlargeGPUmemoryspace
beamsearch.InthesameexperimentswiththeShareGPT
available to store KV cache, while the Alpaca dataset has dataset, we saw 16.2% - 30.5% memory saving on parallel
shortsequences.Inthissetup,Orca(Oracle)andOrca(Pow2) samplingand44.3%-66.3%onbeamsearch.
canalsobatchalargenumberofrequestsdespitetheinef-
6.4 Sharedprefix
| ficiencies | in their memory | management. |     | As a | result, the |     |     |     |     |     |     |
| ---------- | --------------- | ----------- | --- | ---- | ----------- | --- | --- | --- | --- | --- | --- |
performanceofthesystemsbecomescompute-boundrather WeexploretheeffectivenessofvLLMforthecaseaprefix
thanmemory-bound. is shared among different input prompts, as illustrated in
621

|                    |     | Orca (Oracle) |     |     | vLLM |                     | vLLM (bs 8) | vLLM (bs 32) |     |                              |          |     |
| ------------------ | --- | ------------- | --- | --- | ---- | ------------------- | ----------- | ------------ | --- | ---------------------------- | -------- | --- |
|                    |     |               |     |     |      |                     | FT (bs 8)   | FT (bs 32)   |     | )nekot/s( ycnetal dezilamroN | ShareGPT |     |
| ycnetal dezilamroN | 1.0 |               | 1.0 |     |      | 250                 |             |              |     | 17.5                         |          |     |
|                    |     |               |     |     |      | )su( ycnetal lenreK |             |              |     | 15.0                         | Alpaca   |     |
200
12.5
| )nekot/s(        |     |     |     |     |     | 150 |     |     |     | 10.0 |     |     |
| ---------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- |
|                  | 0.5 |     | 0.5 |     |     | 100 |     |     |     | 7.5  |     |     |
5.0
50
2.5
|     |     |       |     |     |     |     | 0              |     |     | 0.0 |            |                 |
| --- | --- | ----- | --- | --- | --- | --- | -------------- | --- | --- | --- | ---------- | --------------- |
|     |     |       |     |     |     |     | 64 128         |     | 256 |     |            |                 |
|     | 0.0 |       | 0.0 |     |     |     | Context length |     |     | 1   | 2 4 8      | 16 32 64 128256 |
|     | 0   | 20 40 | 0   | 20  | 40  |     |                |     |     |     | Block size |                 |
Request rate (req/s) Request rate (req/s) (a)Latencyofattentionkernels. (b)End-to-endlatencywithdif-
ferentblocksizes.
|     | (a) 1-shot prefix prompt |     | (b) 5-shot prefix prompt |     |     |     |     |     |     |     |     |     |
| --- | ------------------------ | --- | ------------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Figure18.Ablationexperiments.
Figure16.Translationworkloadwheretheinputprompts
shareacommonprefix.Theprefixincludes(a)1example
with80tokensor(b)5exampleswith341tokens.
|     |     |     |     |     |     | handle | the long | prompts, | as  | PagedAttention |     | resolves the |
| --- | --- | --- | --- | --- | --- | ------ | -------- | -------- | --- | -------------- | --- | ------------ |
problemofmemoryfragmentationandreservation.
|     | Orca (Max) | Orca (Pow2) | Orca (Oracle) |     | vLLM |     |     |     |     |     |     |     |
| --- | ---------- | ----------- | ------------- | --- | ---- | --- | --- | --- | --- | --- | --- | --- |
ycnetal dezilamroN 1.0
7 AblationStudies
)nekot/s(
0.5
Inthissection,westudyvariousaspectsofvLLMandevalu-
atethedesignchoiceswemakewithablationexperiments.
|     | 0.0 0.0 | 0.2 0.4              | 0.6 | 0.8 |     |     |                      |     |     |     |     |     |
| --- | ------- | -------------------- | --- | --- | --- | --- | -------------------- | --- | --- | --- | --- | --- |
|     |         | Request rate (req/s) |     |     |     | 7.1 | KernelMicrobenchmark |     |     |     |     |     |
Figure17.Performanceonchatbotworkload. ThedynamicblockmappinginPagedAttentionaffectsthe
performanceoftheGPUoperationsinvolvingthestoredKV
cache,i.e.,blockread/writesandattention.Comparedtothe
Fig.10.Forthemodel,weuseLLaMA-13B[52],whichismul-
existingsystems,ourGPUkernels(§5)involveextraover-
tilingual.Fortheworkload,weusetheWMT16[4]English-
headsofaccessingtheblocktable,executingextrabranches,
to-Germantranslationdatasetandsynthesizetwoprefixes
andhandlingvariablesequencelengths.AsshowninFig.18a,
thatincludeaninstructionandafewtranslationexamples.
The first prefix includes a single example (i.e., one-shot) thisleadsto20–26%higherattentionkernellatency,com-
paredtothehighly-optimizedFasterTransformerimplemen-
whiletheotherprefixincludes5examples(i.e.,few-shot).As
|     |     |     |     |     |     | tation. | We believe | the | overhead | is small | as it | only affects |
| --- | --- | --- | --- | --- | --- | ------- | ---------- | --- | -------- | -------- | ----- | ------------ |
showninFig.16(a),vLLMachieves1.67×higherthrough-
|     |     |     |     |     |     | the | attention | operator | but not | the other | operators | in the |
| --- | --- | --- | --- | --- | --- | --- | --------- | -------- | ------- | --------- | --------- | ------ |
putthanOrca(Oracle)whentheone-shotprefixisshared.
model,suchasLinear.Despitetheoverhead,PagedAttention
Furthermore,whenmoreexamplesareshared(Fig.16(b)),
vLLMachieves3.58×higherthroughputthanOrca(Oracle). makesvLLMsignificantlyoutperformFasterTransformerin
end-to-endperformance(§6).
6.5 Chatbot
7.2 ImpactofBlockSize
Achatbot[8,19,35]isoneofthemostimportantapplications
ofLLMs.Toimplementachatbot,weletthemodelgenerate Thechoiceofblocksizecanhaveasubstantialimpactonthe
a response by concatenating the chatting history and the performanceofvLLM.Iftheblocksizeistoosmall,vLLM
lastuserqueryintoaprompt.Wesynthesizethechatting maynotfullyutilizetheGPU’sparallelismforreadingand
historyanduserqueryusingtheShareGPTdataset.Dueto processing KV cache. If the block size is too large, inter-
thelimitedcontextlengthoftheOPT-13Bmodel,wecutthe nalfragmentationincreasesandtheprobabilityofsharing
| prompttothelast1024tokensandletthemodelgenerate |     |     |     |     |     | decreases. |     |     |     |     |     |     |
| ----------------------------------------------- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- |
atmost1024tokens.WedonotstoretheKVcachebetween InFig.18b,weevaluatetheperformanceofvLLMwithdif-
differentconversationroundsasdoingthiswouldoccupythe ferentblocksizes,usingtheShareGPTandAlpacatraceswith
spaceforotherrequestsbetweentheconversationrounds. basicsamplingunderfixedrequestrates.IntheShareGPT
Fig.17showsthatvLLMcansustain2×higherrequest trace,blocksizesfrom16to128leadtothebestperformance.
ratescomparedtothethreeOrcabaselines.SincetheShareGPT In the Alpaca trace, while the block size 16 and 32 work
datasetcontainsmanylongconversations,theinputprompts well,largerblocksizessignificantlydegradetheperformance
formostrequestshave1024tokens.Duetothebuddyallo- sincethesequencesbecomeshorterthantheblocksizes.In
cationalgorithm,theOrcabaselinesreservethespacefor practice,wefindthattheblocksize16islargeenoughto
1024tokensfortherequestoutputs,regardlessofhowthey efficientlyutilizetheGPUandsmallenoughtoavoidsignifi-
predicttheoutputlengths.Forthisreason,thethreeOrca cantinternalfragmentationinmostworkloads.Accordingly,
baselinesbehavesimilarly.Incontrast,vLLMcaneffectively vLLMsetsitsdefaultblocksizeas16.
622

140
120
100 80
60
40
20
0
1 2 4 8 16 32 64 128256
Block size
)sm(
emiT
Recompute 2.5
Swap in Swap out 2.0
Swap in + out 1.5
1.0
0.5
0.0
1 2 4 8 16 32 64 128256
Block size
(a)Microbenchmark
)nekot/s(
ycnetal
dezilamroN
swap-outpolicy,whichexploitsthefactthatprocessinga
Recompute
Swap requestrequiresallofitscorrespondingtokenstatestobe
storedinGPUmemory.Anotherexampleistherecomputa-
tionmethodtorecovertheevictedblocks,whichisnotfeasi-
bleinOS.Besides,vLLMmitigatestheoverheadofmemory
indirectioninpagingbyfusingtheGPUkernelsformemory
accessoperationswiththoseforotheroperationssuchas
(b)End-to-endperformance
attention.
Figure19.(a)Overheadofrecomputationandswappingfor
differentblocksizes.(b)PerformancewhenservingOPT-13B 9 RelatedWork
withtheShareGPTtracesatthesamerequestrate.
Generalmodelservingsystems.Modelservinghasbeen
7.3 ComparingRecomputationandSwapping anactiveareaofresearchinrecentyears,withnumerous
systemsproposedtotacklediverseaspectsofdeeplearning
vLLMsupportsbothrecomputationandswappingasitsre-
modeldeployment.Clipper[11],TensorFlowServing[33],
coverymechanisms.Tounderstandthetradeoffsbetween
Nexus [45], InferLine [10], and Clockwork [20] are some
thetwomethods,weevaluatetheirend-to-endperformance
earlier general model serving systems. They study batch-
andmicrobenchmarktheiroverheads,aspresentedinFig.19.
ing,caching,placement,andschedulingforservingsingle
Ourresultsrevealthatswappingincursexcessiveoverhead
or multiple models. More recently, DVABatch [12] intro-
withsmallblocksizes.Thisisbecausesmallblocksizesoften
ducesmulti-entrymulti-exitbatching.REEF[21]andShep-
resultinnumeroussmalldatatransfersbetweenCPUand
herd[61]proposepreemptionforserving.AlpaServe[28]
GPU,whichlimitstheeffectivePCIebandwidth.Incontrast,
utilizesmodelparallelismforstatisticalmultiplexing.How-
theoverheadofrecomputationremainsconstantacrossdif-
ever,thesegeneralsystemsfailtotakeintoaccounttheauto-
ferentblocksizes,asrecomputationdoesnotutilizetheKV
regressivepropertyandtokenstateofLLMinference,result-
blocks.Thus,recomputationismoreefficientwhentheblock
inginmissedopportunitiesforoptimization.
sizeissmall,whileswappingismoreefficientwhentheblock
sizeislarge,thoughrecomputationoverheadisneverhigher Specializedservingsystemsfortransformers.Dueto
than20%ofswapping’slatency.Formediumblocksizesfrom thesignificanceofthetransformerarchitecture,numerous
16to64,thetwomethodsexhibitcomparableend-to-end specializedservingsystemsforithavebeendeveloped.These
performance. systemsutilizeGPUkerneloptimizations[1,29,31,56],ad-
vancedbatchingmechanisms[14,60],modelparallelism[1,
8 Discussion
41, 60], and parameter sharing [64] for efficient serving.
Amongthem,Orca[60]ismostrelevanttoourapproach.
Applyingthevirtualmemoryandpagingtechniqueto
otherGPUworkloads.Theideaofvirtualmemoryand Comparison to Orca. The iteration-level scheduling in
pagingiseffectiveformanagingtheKVcacheinLLMserving Orca[60]andPagedAttentioninvLLMarecomplementary
becausetheworkloadrequiresdynamicmemoryallocation techniques: While both systems aim to increase the GPU
(sincetheoutputlengthisnotknownapriori)anditsperfor- utilizationandhencethethroughputofLLMserving,Orca
manceisboundbytheGPUmemorycapacity.However,this achievesitbyschedulingandinterleavingtherequestsso
doesnotgenerallyholdforeveryGPUworkload.Forexam- thatmorerequestscanbeprocessedinparallel,whilevLLM
ple,inDNNtraining,thetensorshapesaretypicallystatic, is doing so by increasing memory utilization so that the
andthusmemoryallocationcanbeoptimizedaheadoftime. workingsetsofmorerequestsfitintomemory.Byreducing
Foranotherexample,inservingDNNsthatarenotLLMs, memory fragmentation and enabling sharing, vLLM runs
anincreaseinmemoryefficiencymaynotresultinanyper- more requests in a batch in parallel and achieves a 2-4×
formanceimprovementsincetheperformanceisprimarily speedupcomparedtoOrca.Indeed,thefine-grainedsched-
compute-bound.Insuchscenarios,introducingthevLLM’s uling and interleaving of the requests like in Orca makes
techniquesmayratherdegradetheperformanceduetothe memorymanagementmorechallenging,makingthetech-
extraoverheadofmemoryindirectionandnon-contiguous niquesproposedinvLLMevenmorecrucial.
blockmemory.However,wewouldbeexcitedtoseevLLM’s
Memoryoptimizations.Thewideninggapbetweenthe
techniquesbeingappliedtootherworkloadswithsimilar
computecapabilityandmemorycapacityofacceleratorshas
propertiestoLLMserving.
caused memory to become a bottleneck for both training
LLM-specificoptimizationsinapplyingvirtualmem- andinference.Swapping[23,42,55],recomputation[7,24]
oryandpaging.vLLMre-interpretsandaugmentstheidea andtheircombination[40]havebeenutilizedtoreducethe
ofvirtualmemoryandpagingbyleveragingtheapplication- peakmemoryoftraining.Notably,FlexGen[46]studieshow
specificsemantics.OneexampleisvLLM’sall-or-nothing toswapweightsandtokenstatesforLLMinferencewith
623

limitedGPUmemory,butitdoesnottargettheonlineserv- Joseph,GregBrockman,etal.2021.Evaluatinglargelanguagemodels
ingsettings.OLLA[48]optimizesthelifetimeandlocation trainedoncode.arXivpreprintarXiv:2107.03374(2021).
oftensorstoreducefragmentation,butitdoesnotdofine- [7] TianqiChen,BingXu,ChiyuanZhang,andCarlosGuestrin.2016.
Training deep nets with sublinear memory cost. arXiv preprint
grainedblock-levelmanagementoronlineserving.FlashAt-
arXiv:1604.06174(2016).
tention[13]appliestilingandkerneloptimizationstoreduce
[8] Wei-LinChiang,ZhuohanLi,ZiLin,YingSheng,ZhanghaoWu,Hao
thepeakmemoryofattentioncomputationandreduceI/O Zhang,LianminZheng,SiyuanZhuang,YonghaoZhuang,JosephE.
costs.Thispaperintroducesanewideaofblock-levelmem- Gonzalez,IonStoica,andEricP.Xing.2023.Vicuna:AnOpen-Source
orymanagementinthecontextofonlineserving. ChatbotImpressingGPT-4with90%*ChatGPTQuality. https://lmsys.
org/blog/2023-03-30-vicuna/
10 Conclusion [9] AakankshaChowdhery,SharanNarang,JacobDevlin,MaartenBosma,
GauravMishra,AdamRoberts,PaulBarham,HyungWonChung,
ThispaperproposesPagedAttention,anewattentionalgo- CharlesSutton,SebastianGehrmann,etal.2022. Palm:Scalinglan-
rithm that allows attention keys and values to be stored guagemodelingwithpathways.arXivpreprintarXiv:2204.02311(2022).
[10] DanielCrankshaw,Gur-EyalSela,XiangxiMo,CoreyZumar,Ion
in non-contiguous paged memory, and presents vLLM, a
Stoica,JosephGonzalez,andAlexeyTumanov.2020.InferLine:latency-
high-throughputLLMservingsystemwithefficientmem-
awareprovisioningandscalingforpredictionservingpipelines.In
ory management enabled by PagedAttention. Inspired by Proceedingsofthe11thACMSymposiumonCloudComputing.477–491.
operatingsystems,wedemonstratehowestablishedtech- [11] Daniel Crankshaw, Xin Wang, Guilio Zhou, Michael J Franklin,
niques,suchasvirtualmemoryandcopy-on-write,canbe JosephEGonzalez,andIonStoica.2017. Clipper:ALow-Latency
OnlinePredictionServingSystem.In14thUSENIXSymposiumon
adaptedtoefficientlymanageKVcacheandhandlevarious
NetworkedSystemsDesignandImplementation(NSDI17).613–627.
decodingalgorithmsinLLMserving.Ourexperimentsshow
[12] WeihaoCui,HanZhao,QuanChen,HaoWei,ZiruiLi,DezeZeng,
thatvLLMachieves2-4×throughputimprovementsoverthe
ChaoLi,andMinyiGuo.2022. DVABatch:Diversity-awareMulti-
state-of-the-artsystems. EntryMulti-ExitBatchingforEfficientProcessingofDNNServices
onGPUs.In2022USENIXAnnualTechnicalConference(USENIXATC
Acknowledgement 22).183–198.
[13] TriDao,DanFu,StefanoErmon,AtriRudra,andChristopherRé.
WewouldliketothankXiaoxuanLiu,ZhifengChen,Yan-
2022.Flashattention:Fastandmemory-efficientexactattentionwith
pingHuang,anonymousSOSPreviewers,andourshepherd, io-awareness.AdvancesinNeuralInformationProcessingSystems35
LidongZhou,fortheirinsightfulfeedback.Thisresearchis (2022),16344–16359.
partlysupportedbygiftsfromAndreessenHorowitz,Anyscale, [14] JiaruiFang,YangYu,ChengduoZhao,andJieZhou.2021.TurboTrans-
formers:anefficientGPUservingsystemfortransformermodels.In
Astronomer,Google,IBM,Intel,Lacework,Microsoft,Mo-
Proceedingsofthe26thACMSIGPLANSymposiumonPrinciplesand
hamedBinZayedUniversityofArtificialIntelligence,Sam-
PracticeofParallelProgramming.389–402.
sungSDS,Uber,andVMware. [15] FastAPI.2023.FastAPI.https://github.com/tiangolo/fastapi.
[16] PinGao,LingfanYu,YongweiWu,andJinyangLi.2018.Lowlatency
References rnninferencewithcellularbatching.InProceedingsoftheThirteenth
EuroSysConference.1–15.
[1] RezaYazdaniAminabadi,SamyamRajbhandari,MinjiaZhang,Am-
[17] AmirGholami,ZheweiYao,SehoonKim,MichaelWMahoney,and
marAhmadAwan,ChengLi,DuLi,EltonZheng,JeffRasley,Shaden
KurtKeutzer.2021.Aiandmemorywall.RiseLabMediumPost1(2021),
Smith,OlatunjiRuwase,etal.2022.DeepSpeedInference:Enabling
6.
EfficientInferenceofTransformerModelsatUnprecedentedScale.
[18] Github.2022. https://github.com/features/copilot
arXivpreprintarXiv:2207.00032(2022).
[19] Google.2023. https://bard.google.com/
[2] JimmyLeiBa,JamieRyanKiros,andGeoffreyEHinton.2016.Layer
[20] ArpanGujarati,RezaKarimi,SafyaAlzayat,WeiHao,AntoineKauf-
normalization.arXivpreprintarXiv:1607.06450(2016).
mann,YmirVigfusson,andJonathanMace.2020.Serving{DNNs}like
[3] YoshuaBengio,RéjeanDucharme,andPascalVincent.2000.Aneural
Clockwork:PerformancePredictabilityfromtheBottomUp.In14th
probabilisticlanguagemodel.Advancesinneuralinformationprocess-
USENIXSymposiumonOperatingSystemsDesignandImplementation
ingsystems13(2000).
(OSDI20).443–462.
[4] OndrejBojar,RajenChatterjee,ChristianFedermann,YvetteGra-
[21] Mingcong Han, Hanze Zhang, Rong Chen, and Haibo Chen.
ham,BarryHaddow,MatthiasHuck,AntonioJimenoYepes,Philipp
2022. Microsecond-scale Preemption for Concurrent {GPU-
Koehn,VarvaraLogacheva,ChristofMonz,MatteoNegri,Aurelie
accelerated}{DNN}Inferences.In16thUSENIXSymposiumonOper-
Neveol,MarianaNeves,MartinPopel,MattPost,RaphaelRubino,Car-
atingSystemsDesignandImplementation(OSDI22).539–558.
olinaScarton,LuciaSpecia,MarcoTurchi,KarinVerspoor,andMarcos
[22] KaimingHe,XiangyuZhang,ShaoqingRen,andJianSun.2016.Deep
Zampieri.2016.Findingsofthe2016ConferenceonMachineTrans-
residuallearningforimagerecognition.InProceedingsoftheIEEE
lation.InProceedingsoftheFirstConferenceonMachineTranslation.
conferenceoncomputervisionandpatternrecognition.770–778.
AssociationforComputationalLinguistics,Berlin,Germany,131–198.
[23] Chien-ChinHuang,GuJin,andJinyangLi.2020.Swapadvisor:Push-
http://www.aclweb.org/anthology/W/W16/W16-2301
ingdeeplearningbeyondthegpumemorylimitviasmartswapping.
[5] TomBrown,BenjaminMann,NickRyder,MelanieSubbiah,JaredD
InProceedingsoftheTwenty-FifthInternationalConferenceonArchi-
Kaplan,PrafullaDhariwal,ArvindNeelakantan,PranavShyam,Girish
tecturalSupportforProgrammingLanguagesandOperatingSystems.
Sastry,AmandaAskell,etal.2020. Languagemodelsarefew-shot
1341–1355.
learners.Advancesinneuralinformationprocessingsystems33(2020),
[24] ParasJain,AjayJain,AniruddhaNrusimha,AmirGholami,Pieter
1877–1901.
Abbeel,JosephGonzalez,KurtKeutzer,andIonStoica.2020.Check-
[6] MarkChen,JerryTworek,HeewooJun,QimingYuan,HenriquePonde
mate:Breakingthememorywallwithoptimaltensorrematerialization.
deOliveiraPinto,JaredKaplan,HarriEdwards,YuriBurda,Nicholas
624

ProceedingsofMachineLearningandSystems2(2020),497–511. LanguageModelswithaSingleGPU.arXivpreprintarXiv:2303.06865
[25] TomKilburn,DavidBGEdwards,MichaelJLanigan,andFrankH (2023).
Sumner.1962.One-levelstoragesystem.IRETransactionsonElectronic [47] MohammadShoeybi,MostofaPatwary,RaulPuri,PatrickLeGresley,
Computers2(1962),223–235. JaredCasper,andBryanCatanzaro.2019.Megatron-lm:Trainingmulti-
[26] BrianLester,RamiAl-Rfou,andNoahConstant.2021. Thepower billionparameterlanguagemodelsusingmodelparallelism. arXiv
of scale for parameter-efficient prompt tuning. arXiv preprint preprintarXiv:1909.08053(2019).
arXiv:2104.08691(2021). [48] BenoitSteiner,MostafaElhoushi,JacobKahn,andJamesHegarty.2022.
[27] XiangLisaLiandPercyLiang.2021.Prefix-tuning:Optimizingcontin- OLLA:OptimizingtheLifetimeandLocationofArraystoReducethe
uouspromptsforgeneration.arXivpreprintarXiv:2101.00190(2021). MemoryUsageofNeuralNetworks.(2022). https://doi.org/10.48550/
[28] ZhuohanLi,LianminZheng,YinminZhong,VincentLiu,YingSheng, arXiv.2210.12924
XinJin,YanpingHuang,ZhifengChen,HaoZhang,JosephEGonzalez, [49] IlyaSutskever,OriolVinyals,andQuocVLe.2014. Sequencetose-
etal.2023.AlpaServe:StatisticalMultiplexingwithModelParallelism quencelearningwithneuralnetworks.Advancesinneuralinformation
forDeepLearningServing.arXivpreprintarXiv:2302.11665(2023). processingsystems27(2014).
[29] LingxiaoMa,ZhiqiangXie,ZhiYang,JilongXue,YoushanMiao,Wei [50] RohanTaori,IshaanGulrajani,TianyiZhang,YannDubois,Xuechen
Cui,WenxiangHu,FanYang,LintaoZhang,andLidongZhou.2020. Li,CarlosGuestrin,PercyLiang,andTatsunoriB.Hashimoto.2023.
Rammer:Enablingholisticdeeplearningcompileroptimizationswith StanfordAlpaca:AnInstruction-followingLLaMAmodel. https://
rtasks.InProceedingsofthe14thUSENIXConferenceonOperating github.com/tatsu-lab/stanford_alpaca.
SystemsDesignandImplementation.881–897. [51] ShareGPTTeam.2023. https://sharegpt.com/
[30] NVIDIA.[n.d.].TritonInferenceServer.https://developer.nvidia.com/ [52] HugoTouvron,ThibautLavril,GautierIzacard,XavierMartinet,Marie-
nvidia-triton-inference-server. AnneLachaux,TimothéeLacroix,BaptisteRozière,NamanGoyal,Eric
[31] NVIDIA. 2023. FasterTransformer. https://github.com/NVIDIA/ Hambro,FaisalAzhar,etal.2023.Llama:Openandefficientfoundation
FasterTransformer. languagemodels.arXivpreprintarXiv:2302.13971(2023).
[32] NVIDIA.2023.NCCL:TheNVIDIACollectiveCommunicationLibrary. [53] AshishVaswani,NoamShazeer,NikiParmar,JakobUszkoreit,Llion
https://developer.nvidia.com/nccl. Jones,AidanNGomez,ŁukaszKaiser,andIlliaPolosukhin.2017.At-
[33] ChristopherOlston,NoahFiedel,KirilGorovoy,JeremiahHarmsen,Li tentionisallyouneed. Advancesinneuralinformationprocessing
Lao,FangweiLi,VinuRajashekhar,SukritiRamesh,andJordanSoyke. systems30(2017).
2017. Tensorflow-serving:Flexible,high-performancemlserving. [54] JingWang,YouyouLu,QingWang,MinhuiXie,KejiHuang,andJiwu
arXivpreprintarXiv:1712.06139(2017). Shu.2022. Pacman:AnEfficientCompactionApproachfor {Log-
[34] OpenAI.2020. https://openai.com/blog/openai-api Structured}{Key-Value}StoreonPersistentMemory.In2022USENIX
[35] OpenAI.2022. https://openai.com/blog/chatgpt AnnualTechnicalConference(USENIXATC22).773–788.
[36] OpenAI.2023. https://openai.com/blog/custom-instructions-for- [55] Linnan Wang, Jinmian Ye, Yiyang Zhao, Wei Wu, Ang Li, Shuai-
chatgpt wenLeonSong,ZenglinXu,andTimKraska.2018.Superneurons:Dy-
[37] OpenAI.2023.GPT-4TechnicalReport. arXiv:2303.08774[cs.CL] namicGPUmemorymanagementfortrainingdeepneuralnetworks.
[38] LMSYSORG.2023. ChatbotArenaLeaderboardWeek8:Introduc- InProceedingsofthe23rdACMSIGPLANsymposiumonprinciplesand
ingMT-BenchandVicuna-33B. https://lmsys.org/blog/2023-06-22- practiceofparallelprogramming.41–53.
leaderboard/. [56] XiaohuiWang,YingXiong,YangWei,MingxuanWang,andLeiLi.
[39] Adam Paszke, Sam Gross, Francisco Massa, Adam Lerer, James 2021.LightSeq:AHighPerformanceInferenceLibraryforTransform-
Bradbury, Gregory Chanan, Trevor Killeen, Zeming Lin, Natalia ers.InProceedingsofthe2021ConferenceoftheNorthAmericanChapter
Gimelshein,LucaAntiga,etal.2019. Pytorch:Animperativestyle, oftheAssociationforComputationalLinguistics:HumanLanguageTech-
high-performancedeeplearninglibrary.Advancesinneuralinforma- nologies:IndustryPapers.113–120.
tionprocessingsystems32(2019). [57] YizhongWang,YeganehKordi,SwaroopMishra,AlisaLiu,NoahA
[40] ShishirGPatil,ParasJain,PrabalDutta,IonStoica,andJosephGon- Smith,DanielKhashabi,andHannanehHajishirzi.2022.Self-Instruct:
zalez.2022.POET:TrainingNeuralNetworksonTinyDeviceswith AligningLanguageModelwithSelfGeneratedInstructions. arXiv
IntegratedRematerializationandPaging.InInternationalConference preprintarXiv:2212.10560(2022).
onMachineLearning.PMLR,17573–17583. [58] Thomas Wolf, Lysandre Debut, Victor Sanh, Julien Chaumond,
[41] ReinerPope,SholtoDouglas,AakankshaChowdhery,JacobDevlin, ClementDelangue,AnthonyMoi,PierricCistac,TimRault,RémiLouf,
JamesBradbury,AnselmLevskaya,JonathanHeek,KefanXiao,Shivani MorganFuntowicz,etal.2020.Transformers:State-of-the-artnatural
Agrawal,andJeffDean.2022.EfficientlyScalingTransformerInference. languageprocessing.InProceedingsofthe2020conferenceonempirical
arXivpreprintarXiv:2211.05102(2022). methodsinnaturallanguageprocessing:systemdemonstrations.38–45.
[42] Jie Ren, Samyam Rajbhandari, Reza Yazdani Aminabadi, Olatunji [59] YonghuiWu,MikeSchuster,ZhifengChen,QuocVLe,Mohammad
Ruwase,ShuangyanYang,MinjiaZhang,DongLi,andYuxiongHe. Norouzi,WolfgangMacherey,MaximKrikun,YuanCao,QinGao,
2021.ZeRO-Offload:DemocratizingBillion-ScaleModelTraining..In KlausMacherey,etal.2016. Google’sneuralmachinetranslation
USENIXAnnualTechnicalConference.551–564. system:Bridgingthegapbetweenhumanandmachinetranslation.
[43] Reuters.2023. https://www.reuters.com/technology/tech-giants-ai- arXivpreprintarXiv:1609.08144(2016).
like-bing-bard-poses-billion-dollar-search-problem-2023-02-22/ [60] Gyeong-InYu,JooSeongJeong,Geon-WooKim,SoojeongKim,and
[44] AmazonWebServices.2023. https://aws.amazon.com/bedrock/ Byung-GonChun.2022. Orca:ADistributedServingSystemfor
[45] HaichenShen,LequnChen,YuchenJin,LiangyuZhao,BingyuKong, {Transformer-Based}GenerativeModels.In16thUSENIXSymposium
MatthaiPhilipose,ArvindKrishnamurthy,andRaviSundaram.2019. onOperatingSystemsDesignandImplementation(OSDI22).521–538.
Nexus:AGPUclusterengineforacceleratingDNN-basedvideoanal- [61] HongZhang,YupengTang,AnuragKhandelwal,andIonStoica.2023.
ysis.InProceedingsofthe27thACMSymposiumonOperatingSystems SHEPHERD:ServingDNNsintheWild.In20thUSENIXSymposiumon
Principles.322–337. NetworkedSystemsDesignandImplementation(NSDI23).USENIXAs-
[46] YingSheng,LianminZheng,BinhangYuan,ZhuohanLi,MaxRyabinin, sociation,Boston,MA,787–808. https://www.usenix.org/conference/
DanielYFu,ZhiqiangXie,BeidiChen,ClarkBarrett,JosephEGon- nsdi23/presentation/zhang-hong
zalez,etal.2023. High-throughputGenerativeInferenceofLarge
625

[62] SusanZhang,StephenRoller,NamanGoyal,MikelArtetxe,MoyaChen, EricPXing,etal.2022. Alpa:AutomatingInter-andIntra-Operator
ShuohuiChen,ChristopherDewan,MonaDiab,XianLi,XiVictoria ParallelismforDistributedDeepLearning.In16thUSENIXSymposium
Lin,etal.2022.Opt:Openpre-trainedtransformerlanguagemodels. onOperatingSystemsDesignandImplementation(OSDI22).559–578.
arXivpreprintarXiv:2205.01068(2022). [64] ZheZhou,XuechaoWei,JiejingZhang,andGuangyuSun.2022.PetS:
[63] LianminZheng,ZhuohanLi,HaoZhang,YonghaoZhuang,Zhifeng AUnifiedFrameworkforParameter-EfficientTransformersServing.In
Chen,YanpingHuang,YidaWang,YuanzhongXu,DanyangZhuo, 2022USENIXAnnualTechnicalConference(USENIXATC22).489–504.
626
