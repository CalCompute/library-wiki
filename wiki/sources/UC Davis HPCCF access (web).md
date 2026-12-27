---
title: UC Davis HPCCF access (web)
type: source
created: 2026-12-25
updated: 2026-12-25
source_count: 1
tags: [D, uc-davis, hpc, ssh, access, authentication, user-guide]
elements: [D]
origin: web
tier: primary
citable: yes, attributed
url: https://raw.githubusercontent.com/ucdavis/hpccf-docs/main/docs/general/access.md
rehost: no
---

# UC Davis HPCCF access (web)

## Citation

UC Davis High Performance Computing Core Facility (HPC@UCD). "How do I access a cluster?" Page `docs/general/access.md` of the HPC@UCD documentation repository on GitHub. https://raw.githubusercontent.com/ucdavis/hpccf-docs/main/docs/general/access.md. Fetched 2026-12-17; read 2026-12-25. Cached copy: `.cache/web/2026-12-17 UC Davis HPCCF access.md`.

## Bottom line

- Users connect to an HPC@UCD cluster with SSH. Most clusters need an SSH key pair, not a password. Hive also accepts the UC Davis campus passphrase.
- HPC@UCD does not allow a user to have more than one SSH key. Key changes go through the Hippo account portal.
- The page also covers terminals, SSH agents, config files, `tmux`, Mosh and X11 forwarding.

## Background

The page is a how-to for new users of the Farm, Franklin and Hive clusters. A user's login name is the UC Davis Login ID. It tells users to use the key type `ecdsa` with 384 bits.

## Key claims

- "Most HPC clusters require an SSH key pair for authentication instead of a password. The exception is Hive, which also accepts your UC Davis campus passphrase." (introduction)
- "Replace `cluster` with `farm`, `franklin`, or `hive` depending on which cluster you have access to." (How do I connect to a cluster?)
- "No. For security reasons, HPC@UCD does not allow a user to use multiple SSH keys." (Can I use multiple SSH keys?)
- "All SSH key updates are handled through [Hippo](https://hippo.ucdavis.edu)." (How do I update my SSH key?)
- "`tmux` is installed on all HPC clusters." (Keeping sessions alive with tmux)

## Evidence and method

A user guide with commands. It is an operating instruction and not a policy.

## Limits

- The copy ends before the section on X11 for macOS and Windows and the fingerprint list the page mentions.
- It says nothing about who is eligible for an account. The index page has the onboarding model.
- It says nothing about CalCompute.
