---
title: Hadfield-Menell et al 2016 NeurIPS Cooperative Inverse Reinforcement Learning (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, nips, value-alignment, reinforcement-learning, game-theory, uc-berkeley]
elements: [A]
origin: web
tier: peer-reviewed
citable: yes
url: https://papers.nips.cc/paper_files/paper/2016/file/c3395dd46c34fa7fd8d729d8cf88b7a8-Paper.pdf
rehost: no
---

# Hadfield-Menell et al 2016 NeurIPS Cooperative Inverse Reinforcement Learning (web)

## Citation

Dylan Hadfield-Menell, Anca Dragan, Pieter Abbeel and Stuart Russell, Electrical Engineering and Computer Science, University of California at Berkeley. "Cooperative Inverse Reinforcement Learning." 30th Conference on Neural Information Processing Systems (NIPS 2016), Barcelona, Spain. Neural Information Processing Systems Foundation, 2016. 9 pages. https://papers.nips.cc/paper_files/paper/2016/file/c3395dd46c34fa7fd8d729d8cf88b7a8-Paper.pdf. The file gives no DOI. Not rehosted: the download stays in `.cache/`. Read 2026-12-20.

## Bottom line

- The paper defines the value alignment problem as a two-player game, cooperative inverse reinforcement learning (CIRL). A human and a robot both receive the human's reward, and only the human knows it.
- It shows that an optimal pair of policies for this game reduces to a single-agent partially observable Markov decision process (POMDP). It also shows that a human who acts as an expert in isolation is not the best teacher.
- A test on a grid navigation task, with 500 reward parameters, compares a best-response teacher with expert demonstration. The best-response teacher does better on all three measures.

## Background

The paper is a conference paper from the University of California, Berkeley. It starts from inverse reinforcement learning (IRL), which infers an agent's reward function from the agent's behavior. The authors name two flaws in using IRL for value alignment. A robot should not adopt the human's reward as its own. IRL also assumes that observed behavior is optimal. Section 2 compares the model with IRL, optimal teaching and principal-agent models.

## Key claims

- "We propose a formal definition of the value alignment problem as cooperative inverse reinforcement learning (CIRL)." (Abstract)
- "A CIRL problem is a cooperative, partial-information game with two agents, human and robot; both are rewarded according to the human’s reward function, but the robot does not initially know what this is." (Abstract)
- "We show that computing optimal joint policies in CIRL games can be reduced to solving a POMDP, prove that optimality in isolation is suboptimal in CIRL, and derive an approximate CIRL algorithm." (Abstract)
- "IRL assumes that observed behavior is optimal in the sense that it accomplishes a given task efficiently. This precludes a variety of useful teaching behaviors." (1 Introduction)
- "Returning to Wiener’s warning, we believe that the best solution is not to put a specific purpose into the machine at all, but instead to design machines that provably converge to the right purpose as they go along." (5 Conclusion and Future Work)

## Evidence and method

The paper is a theory paper with one simulated test. The test is a 2D navigation task on a discrete grid. The human is an algorithm, not a person. Its simulated robot uses Maximum-Entropy IRL.

Two teaching policies are compared (demonstration by expert and approximate best response), with 3 or 10 features, in 4 conditions. Each condition uses 500 random reward parameters. The primary measure is regret. The two secondary measures are KL-divergence and the l2-norm of the reward vector. Section 4.2 reports that the best-response policy beats demonstration by expert on all measures.

The funding line reads: "This work was supported by the DARPA Simplifying Complexity in Scientific Discovery (SIMPLEX) program, the Berkeley Deep Drive Center, the Center for Human Compatible AI, the Future of Life Institute, and the Defense Sciences Office contract N66001-15-2-4048." (Acknowledgments). The file prints no review record. The library labels it peer-reviewed because it appears in the proceedings of the conference.

## Limits

- The test uses one simulated domain with rewards that are linear in the features. It has no human participants and no real robot.
- The reduction assumes that both actors follow a set coordination policy. The paper says: "This is clearly infeasible in reality, although it may nonetheless be helpful in training humans to be better teachers." (5 Conclusion and Future Work)
- The paper leaves open how two independent actors reach policies that are mutual best responses. It calls this "An important avenue for future research" (5 Conclusion and Future Work).
- The paper gives no figures for the compute that the test used.
- The Markdown copy of this PDF has lost the spaces between words. The quotations come from the text of the original PDF.
