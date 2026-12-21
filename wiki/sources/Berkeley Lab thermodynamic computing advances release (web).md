---
title: Berkeley Lab thermodynamic computing advances release (web)
type: source
created: 2026-12-20
updated: 2026-12-20
source_count: 1
tags: [A, thermodynamic-computing, energy-efficiency, nersc, perlmutter, molecular-foundry, national-labs, machine-learning, press-release]
elements: [A]
origin: web
tier: institutional
citable: yes
url: https://newscenter.lbl.gov/2026/03/05/thermodynamic-computing-advances-with-design-and-training/
rehost: yes
---

# Berkeley Lab thermodynamic computing advances release (web)

## Citation

Elizabeth Ball. "Thermodynamic Computing Advances with Design and Training." News from Berkeley Lab, Lawrence Berkeley National Laboratory (Berkeley Lab), March 5, 2026. https://newscenter.lbl.gov/2026/03/05/thermodynamic-computing-advances-with-design-and-training/. Copy: [`raw/web/2026-12-19 Berkeley Lab thermodynamic computing advances release.md`](../../raw/web/2026-12-19%20Berkeley%20Lab%20thermodynamic%20computing%20advances%20release.md) (original: `2026-12-19 Berkeley Lab thermodynamic computing advances release.html` beside it). Read 2026-12-19.

## Bottom line

- The release describes a design and training framework for a thermodynamic computer that works like a neural network. Researchers at the Molecular Foundry and the National Energy Research Scientific Computing Center (NERSC) wrote it.
- A thermodynamic computer uses thermal noise as its power source. The release says this could cut the energy that machine learning needs.
- The researchers trained the model in digital simulation. They used 96 graphics processing units (GPUs) in parallel on the Perlmutter supercomputer at NERSC.
- The work is simulation only. The team looks for experimental partners to build hardware.

## Background

Berkeley Lab is a U.S. Department of Energy (DOE) national laboratory that the University of California manages. The Molecular Foundry and NERSC are DOE user facilities at the laboratory. The release reports a paper in Nature Communications by Stephen Whitelam and Corneel Casert. It is a news item, not the paper.

## Key claims

- "Modern computing requires energy: a single Google search, for example, consumes enough energy to power a six-watt LED for three minutes." (Opening paragraphs)
- "Classical and quantum computing fight noise; thermodynamic computing is powered by it." (Quotation of Stephen Whitelam, "Thermodynamic computing is noise-powered")
- "This training framework is considerably more costly than the methods used to train digital networks, but it yields a computer that can operate using very little energy after it’s built and trained." (Section "Inverted training")
- "Training a thermodynamic neural network by simulating it digitally is expensive, but once trained and built as physical hardware,  we can perform inference on that hardware for a very low energy cost" (Quotation of Corneel Casert, section "Inverted training")
- "Currently, the team is looking for experimental partners to make both hardware and software a reality" (Section "More hardware, more algorithms")

## Evidence and method

The document is a laboratory news release with quotations from the two researchers. It describes the method in prose: a genetic algorithm that evaluates billions of noisy trajectories in each generation. It says the researchers simulated more than a trillion runs of a thermodynamic computer. It gives no measured energy figures for hardware, because no hardware exists yet.

## Limits

The release does not give the paper's data, error rates or an energy comparison with digital hardware. It does not state a date for working hardware. The claim of lower energy use rests on the authors' design and simulation. The release does not discuss California compute programs or costs.
