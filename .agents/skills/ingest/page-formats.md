# Page formats

The sections and rules of each kind of page. The rules in [AGENTS.md](../../../AGENTS.md) apply too.

**Source page** (`wiki/sources/<title>.md`):

1. `## Citation`: author or body, title, publisher or venue, date, the publisher's URL, and the date you read it. For a rehosted source, add the `raw/` path.
2. `## Bottom line`: what the document is and what it says, in two or three lines. No claim about where the Report is heading.
3. `## Background`: what the document is and who published it, in two to five sentences.
4. `## Key claims`: three or more word-for-word quotes, each with its page or section.
5. `## Evidence and method`: what kind of document it is and what evidence it gives.
6. `## Limits`: what it does not cover. A contradiction with another source is a flag: `> ⚠️ Contradiction: ...`, with both sources cited.

**Profile page**: a source page about one person or their organisation (a staff bio, ORCID record, award notice, personal site), tagged `people`. It is listed on that person's entity page, not on a reading list.

**Element reading list** (`wiki/elements/<L> - <Title>.md`): the statute text for the element, then `## Reading list` with every source tagged with that element, grouped by tier (primary, peer-reviewed, institutional, preprint, corporate, trade). One line per source: link and a one-line summary. No synthesis.

**Entity page** (`wiki/entities/<name>.md`): one page for each publisher, each institution that a directory page lists, and each person on the team. A publisher's or listed institution's page with `mirror: yes` comes from the consortium's wiki; this library writes only the others. A publisher or a listed institution is a person or institution with `kind: person | institution`: `## Bottom line` (who it is, in one or two lines; every name, number and quotation in it is in a cited source page), `## Why they matter` (what the sources say it did or does on the elements, each line cited), Affiliations and Background facts, each cited, and a Sources list; or a person on the team, with `member: yes`, `group: consortium | supporting | operations | advocates | legislative`, `institution`, `position` and `role` as californiacompute.org states them, `order` and `photo`: `## Bottom line`, then `## Affiliations` and `## Background` from the person's public profile pages, each line cited, then `## Sources` and `## Links` (the person's public links). This page is the person's public profile; californiacompute.org links to it. No contact details, and no `profile` field.

An entity page that `raw/assets/IMAGES.md` lists shows the image of its row, with its credit (Nov. 19, 2026). Put it under the page title: `![<Page>](../../<File>)` with the path URL-encoded, a blank line, then the credit line in italics, `_<Credit>_`. An entity page with no row shows no image. The consortium's wiki writes the images and `IMAGES.md`. Do not fetch, add, change or remove an image or a credit line yourself.

**Concept page** (`wiki/concepts/<topic>.md`): the notice line, then what each source says about the topic, side by side, each claim cited. Where sources disagree, show both.

**Analysis page** (`wiki/analyses/<short title>.md`): the notice line, then `Asked by a visitor, YYYY-MM-DD.` and the question, then the answer from the library's sources, each claim cited.

**Directory page** (`wiki/directories/<topic>.md`, `mirror: yes`, written by the consortium's wiki; the rules below are the ones it follows): the notice line, then a table of records on one topic, for example California's AI compute programs, resources and organizations. One row for each record.

- Every row cites one or more source pages in this library, with links. A row states only what its cited sources say. It never states a fact that no source page in this library supports.
- Each row gives the date (YYYY-MM-DD) when you last checked its facts against its sources. Change it only when you check every cell of the row.
- The compute programs directory ([California AI compute programs and resources](wiki/directories/California%20AI%20compute%20programs%20and%20resources.md)) uses these columns, in this order: `Name | Kind | Operator | California region | Serves | Offers | Domains | Status | Cost | Access | Get access | Link | Sources | Checked`.
  - Kind: program, resource, organization or project.
  - Operator: the organization that runs the record, as a cited source names it. A source states it when it says who runs, operates, manages, hosts or administers the record, or when the record's own page, published by that organization, presents the record as its own (Nov. 29, 2026). A funder, a sponsor, a vendor or a partner is not the operator. An award to an institution does not state it. A project row gives the lead institution that a source names. An organization row has an operator only when a cited source says that another organization runs or hosts it. Write the name as the research institutions directory gives it, or as its entity page is titled; otherwise as the source prints it. A unit can come before its institution when a source gives both. Separate two or more operators with a semicolon. Plain text, no link. Leave the cell blank when no cited source states it, or when the cited sources disagree. Never take it from the record's name, from memory or from a source that the row does not cite.
  - California region: `Statewide`, `National`, or one or more of the 13 Jobs First regions. Spell them as page 7 of [CJF Investment Playbook 2025 (web)](wiki/sources/CJF%20Investment%20Playbook%202025%20%28web%29.md) prints them. Give a region name only when a cited source gives a county, city or campus that the Playbook places in that region. The row then cites the Playbook's source page too. Otherwise leave the cell blank.
  - Serves: zero or more of `UC; CSU; Community colleges; Government; Nonprofits; Industry; Public`. Give only the groups that a cited source names as users or as eligible.
  - Offers: what a user gets. Zero or more of this fixed list: `GPU compute; CPU compute; Cloud credits; Data access; Network; Training; Funding; Advice and support`.
  - Domains: one or more of this fixed list: `Compute; Data and networks; Workforce and learning; Health and life sciences; Energy and physical sciences; Agriculture and environment; Government services; Governance and policy; Funding`.
  - Status: operating, announced, funded, selected, paused, closed or historical.
  - Cost: one of `Free`, `Fee`, `Credits`, `Not stated`. A short note can follow in parentheses, for example `Fee (recharge rates)` or `Free (allocation by proposal)`. `Credits` means that the user receives credits to spend with a provider.
  - Access: who can use it, in one line.
  - Get access: the route, in one line, as a source states it. Give where to apply or sign in, what to submit, and the review time or deadline when a source states it. For example "Allocation request to the NAIRR Pilot; Start-Up requests reviewed in about two weeks". Write `Not stated` when no cited source gives a route. Say so when a source reports a paused or closed route.
  - Link: one public address of the record itself (its own program, access or apply page), written as a bare `https://` address. A cited source page in this library must carry the address, in its `url` frontmatter or in its text. The raw or cached copy of that source counts as its text. Leave the cell blank when no cited source gives one. Never guess or build an address.
- The research institutions directory ([California research institutions](wiki/directories/California%20research%20institutions.md)) uses these columns, in this order: `Name | Designation | Control | City | California region | Latitude | Longitude | Link | Sources | Checked`.
  - Designation: the 2025 Research Activity Designation of the Carnegie Classification of Institutions of Higher Education, as Carnegie prints it, or `National laboratory`.
  - Control: `Public`, `Private` or `Federal`. `Public` and `Private` are Carnegie's control value; `Private` stands for Carnegie's `Private not-for-profit` and `Private for-profit`. `Federal` is for a U.S. Department of Energy (DOE) laboratory.
  - California region: one of the 13 Jobs First regions, by the rule of the compute programs directory. Give it only when a cited source gives a county or city that page 7 of the Playbook places in that region. The row then cites the Playbook's source page too. Otherwise leave the cell blank.
  - Latitude and Longitude: decimal degrees as a cited source prints them, rounded to four decimals or not. Leave them blank when no cited source gives them. Never estimate, geocode or take them from memory.
  - City and Link: only when a cited source states them. Link is the institution's own public address, as a bare `https://` address that a cited source page or its raw or cached copy carries. Never guess or build an address.
  - Each institution in this directory has an entity page.
- The AI laws directory ([California AI laws](wiki/directories/California%20AI%20laws.md)) uses these columns, in this order: `Name | Kind | Status | Topics | Concerns | Summary | Requires | Key dates | Enforcement | Related | Link | Sources | Checked`. One row for each enacted California law, executive order, adopted regulation or state policy on artificial intelligence. Never a pending bill. CaliforniaCompute.org's California AI Law Directory reads its rows.
  - Name: the number and the official title, as a cited source gives them, for example `SB 813, Independent verification organizations`. An order or policy has its own name.
  - Kind: `Statute`, `Executive order`, `Regulation`, `State policy` or `Directive`.
  - Status: the latest step that a cited source states: `Signed`, `Enrolled`, `In effect`, `Published` or `Announced`.
  - Topics: zero or more of this fixed list: `Frontier models; Audits and verification; Chatbots; Transparency and provenance; Synthetic media; Employment; Privacy and automated decisions; Health care; Education; Courts and legal practice; Civil liability; Government use and procurement; Security and incidents`. Give a topic only when the title or a cited source states it.
  - Concerns: who has a duty under it. Zero or more of this fixed list: `Frontier developers; Generative AI providers; Online platforms; Model hosting platforms; Device manufacturers; Chatbot operators; AI auditors; Employers; Businesses under the California Consumer Privacy Act; Health AI developers; Health care providers; Health plans and insurers; Attorneys and arbitrators; State contractors and vendors; State agencies; Law enforcement agencies; Public colleges and universities; Any person`. Give only the groups that a cited source names.
  - Summary: one sentence in plain words that says what the law does. Never a quotation.
  - Requires: the duties, in plain words, separated by semicolons. Each is a fact that a cited source states. Leave it blank when the sources give only the title.
  - Key dates: each date as `YYYY-MM-DD: what happens`, separated by semicolons: when it was signed or took effect, and each deadline that a cited source states. Never work a date out, for example from "within 120 days".
  - Enforcement: who enforces it and the penalty, only when a cited source states them.
  - Related: the Name of each other row that it amends, carries out or depends on.
  - Link: the public address of the law's own text, by the Link rule of the compute programs directory.
- A cell with several values separates them with `; ` (a semicolon and a space).
- Do not rate, rank or judge the quality of a record. Do not write what CalCompute or the Report should do.
- Do not write who suggested, shared or said something about a record.
- If a record has no source page in this library, do not add its row. The row waits until the ingest skill adds the source.
