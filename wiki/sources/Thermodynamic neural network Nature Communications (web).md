---
title: Thermodynamic neural network Nature Communications (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, thermodynamic-computing, neural-network, simulation, lawrence-berkeley-national-laboratory, nersc, doe]
elements: [A]
origin: web
tier: peer-reviewed
citable: yes
url: https://www.nature.com/articles/s41467-025-67958-0_reference.pdf
rehost: no
---

# Thermodynamic neural network Nature Communications (web)

## Citation

Stephen Whitelam and Corneel Casert. "Nonlinear thermodynamic computing out of equilibrium." Nature Communications 17:1189 (2026). DOI https://doi.org/10.1038/s41467-025-67958-0. Received 2025-02-24, accepted 2025-12-12. No publication day on the page. https://www.nature.com/articles/s41467-025-67958-0_reference.pdf. Read 2026-12-19.

## Bottom line

- The paper designs a thermodynamic computer that performs nonlinear calculations, in or out of thermal equilibrium, at specified observation times.
- The design uses circuits with a fluctuating variable in a quartic potential. The authors call them thermodynamic neurons. Networks of them act as universal function approximators.
- The authors simulate a digital model and tune its parameters with a genetic algorithm. A 3-layer network reaches about 93% test-set accuracy on the MNIST handwritten-digit set.
- The work is a simulation. The authors propose hardware options but do not build a device.

## Background

The authors work at Lawrence Berkeley National Laboratory (the Molecular Foundry and the National Energy Research Scientific Computing Center, NERSC). Thermodynamic computing uses thermal fluctuations to compute, where classical computing treats them as noise. Earlier thermodynamic computers work in equilibrium and do linear algebra. The Markdown copy of this PDF lost most spaces between words, so a reader should use the original PDF.

## Key claims

- "Classical computing aims to suppress thermal fluctuations, while" (Discussion)
- "computers focus on doing linear algebra in equilibrium, using the" (Discussion)
- "genetic algorithm, instructing it to minimize the cross-entropy" (Results, Machine learning with a thermodynamic computer)
- "after training is about 93%, which is not state-of-the-art" (Results, Machine learning with a thermodynamic computer)
- "proposed design, sketched in Fig. 2, could be implemented using" (Discussion)

## Evidence and method

The paper is a peer-reviewed theory and simulation study. It simulates a digital model of the network. It trains the model with a genetic algorithm on a graphics processing unit (GPU) and on single-processor CPUs. Two tests are a cosine target function and MNIST classification. The acknowledgements state that the research used NERSC resources and that the U.S. Department of Energy Office of Science funded it.

## Limits

- The paper reports simulations only. It gives no hardware measurement, energy figure or cost.
- The authors state that 93% accuracy is below the state of the art on MNIST.
- The page does not mention California programs, AI model training at scale or public compute access.
- The Markdown copy has garbled text. The quotations above are the segments that keep their spaces.
