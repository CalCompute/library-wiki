---
title: Pydantic AI Model Registry Email triage leaderboard 2026-12-17 (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, pydantic, benchmark, email-triage, decision-models, leaderboard]
elements: [A]
origin: web
tier: corporate
citable: yes, attributed
url: https://pydantic.dev/models/benchmarks/email_triage/
rehost: no
---

# Pydantic AI Model Registry Email triage leaderboard 2026-12-17 (web)

## Citation

Pydantic. "Pydantic AI - Email triage." Model Registry benchmark page, results updated 2026-12-17. https://pydantic.dev/models/benchmarks/email_triage/. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 Pydantic AI Model Registry Email triage leaderboard 2026-12-17 (web).html`, text copy `.cache/web/2026-12-24 Pydantic AI Model Registry Email triage leaderboard 2026-12-17 (web).md`.

## Bottom line

- The page ranks 43 "decision" models on 516 real emails from one inbox. Gemini Decision 2 ranks first at 92.0%. Joey 1 ranks last at 55.1%. The median is 84.7%.
- A model reads one email and answers six typed questions about it. The score is the share of fields that are right.
- Pydantic runs the tests itself and publishes the scores under CC BY 4.0. The emails are private.

## Background

Pydantic is a software company. It makes the Pydantic AI agent library and the Pydantic AI Gateway, which gives one API key for many models. Its Model Registry lists models with prices, speeds and benchmark scores. This page is one of the registry's Pydantic AI decision benchmarks, and the registry lists the 43 models here as decision models.

The six questions ask:

- what the inbox should do with the email (spam, ignore, relevant or important);
- what kind of email it is;
- whether it needs a reply;
- whether it is phishing;
- how urgent it is;
- what it asks the owner to do.

## Key claims

- "Email triage measures how well a model sorts real email: it reads one email and answers six typed questions about it." (page summary)
- "The 516 emails are real, from one working inbox: spam, email that was answered, and email that was archived or left unread." (Description)
- "The answer key is what most of three language models said (Claude Opus 5.5, GPT-6.2 Sol and Gemini 4 Carbon), each reading the email alone; where they differed from what the inbox's owner had done with an email, the owner checked and judged the models right." (Description)
- "The emails are private and are not published: this page shows scores, costs and times only." (Description)
- "The key comes from language models, which favours models that read email as they do." (Caveats)
- "Only two of the 516 emails are phishing." (Caveats)

## Evidence and method

A company runs its own benchmark. The page gives "Scores from Pydantic, Our own runs" and a licence of CC BY 4.0 for the scores. The score is the share of fields that are right. The results table gives each model's score, cost per case, model time per case and blended price per million tokens (three input to one output).

The table's range, taken from the page:

- Scores run from 92.0% (Gemini Decision 2) to 55.1% (Joey 1).
- Cost per case is at most $0.0027 (HeyGen Decision 1). Model time per case runs from 0.2 seconds to 28.1 seconds (Kev 4B).
- The page's caveats say the score range is narrow. They also say "Far fewer emails have all six fields right, from 12% to 75%".
- Pydantic called each model on the vendor's own API where it has a key, and otherwise on OpenRouter's decisions endpoint. The caveats say that route adds to the model time shown.

Pydantic replaced unguessable ids, codes and passwords in the emails before any model read them. It left out meeting notes and job applications.

## Limits

> ⚠️ Contradiction: the Caveats say "The share of fields right is 77 to 95 for every model", and the results table on the same page gives 92.0% for the best model and 55.1% for the lowest. Joey 1 (55.1%), Classify-1 (69.4%) and Kev 4B (75.3%) fall below 77. No model reaches 95. The page does not explain the difference.

- The emails are private, so a reader cannot rerun the test. The page has no per-email result.
- The key comes from three language models. None of the three is in the results table. The page says the key favours models that read email as they do.
- Only two emails are phishing. A phishing score rests on very few cases.
- The page states no date for when Pydantic ran each model. Its footer says "Updated 2026-12-24", and the results line says 17 Dec 2026.
- The page does not mention compute capacity, public compute or California.
