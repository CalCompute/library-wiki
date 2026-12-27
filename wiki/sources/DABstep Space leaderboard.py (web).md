---
title: DABstep Space leaderboard.py (web)
type: source
created: 2026-12-24
updated: 2026-12-24
source_count: 1
tags: [A, adyen, hugging-face, benchmark, data-analysis, agents, leaderboard, evaluation-method]
elements: [A]
origin: web
tier: corporate
citable: yes, attributed
url: https://huggingface.co/spaces/adyen/DABstep/raw/main/dabstep_benchmark/leaderboard.py
rehost: no
---

# DABstep Space leaderboard.py (web)

## Citation

Adyen (Hugging Face Space adyen/DABstep). `dabstep_benchmark/leaderboard.py`, the Python code that checks submissions to the DABStep Leaderboard and builds its two score tables. Publication date not stated. https://huggingface.co/spaces/adyen/DABstep/raw/main/dabstep_benchmark/leaderboard.py. Fetched 2026-12-24. Read 2026-12-24. Cached copy: `.cache/web/2026-12-24 DABstep Space leaderboard.py (web).txt`, text copy `.cache/web/2026-12-24 DABstep Space leaderboard.py (web).md`.

## Bottom line

- The code shows how DABStep takes a submission. It checks the file and the form fields, scores each answer against hidden answers, and stores the result. It ranks submissions by accuracy on the Hard level, then the Easy level.
- A new submission is unvalidated by default. The code builds one validated and one unvalidated table.
- The code keeps the submitter's contact address in a separate internal dataset, not in the public one.

## Background

DABStep is a benchmark of data analysis questions for AI agents. Adyen runs it as a Hugging Face Space with the dataset owner name `adyen`. The file is the Space's leaderboard module. It is written for the Gradio and pandas libraries. The sibling file `content.py` holds the page text (see [DABstep Space content.py (web)](DABstep%20Space%20content.py%20%28web%29.md)).

## Key claims

- `HF_INTERNAL_DATASET_PATH = f"{OWNER}/DABstep-internal"` (module settings). The tasks with ground-truth answers and the contact records load from this internal dataset. The public dataset holds the tasks, submissions and task scores.
- `mandatory_columns = ["agent_answer", "task_id"]` (validate_submission). The code also accepts `reasoning_trace`, and refuses a file with other columns, with NaN values or with non-string columns.
- `allowed_pattern = re.compile(r'^[a-zA-Z0-9 _.-]+$')` (process_submission). The agent name and organisation can have only letters, digits, spaces, dots, dashes and low lines.
- `submission_df["validated"] = False #unvalidated by default` (process_submission).
- `"avg_score_lvl_easy": "Easy Level Accuracy (%)",` and `"avg_score_lvl_hard": "Hard Level Accuracy (%)",` (generate_leaderboard_df).
- `by=["Hard Level Accuracy (%)", "Easy Level Accuracy (%)"],` (generate_leaderboard_df). The code sorts in descending order on both columns.

## Evidence and method

The file is source code. It gives these steps:

1. A submitter gives an agent name, a model family, an organisation, an email address, an optional repository link and a JSON-lines file.
2. The code refuses a submission in four cases. A field is empty. The email has no "@". The link is not a valid https address. The submission id (organisation and agent name) exists already.
3. A call to `evaluate`, imported from `dabstep_benchmark.utils`, scores each answer against the hidden tasks. The code then uploads the submission and the task scores to the public dataset.
4. The leaderboard averages each submission's task scores by `level` and gives percentages to two decimals. It shows one table for validated and one for unvalidated submissions.

The file has comments around code that counted reasoning steps.

## Limits

- The scoring function `evaluate` is in another module. This page did not read it, so it cannot say how answers are matched.
- The file does not say what the Easy and Hard levels contain or how many questions each has.
- The code has no step that sets `validated` to true. A person or another script must do that.
- The file stores each submission under the organisation name and the user name of the person who signed in. This page does not repeat any such names.
- The file does not mention compute capacity, public compute or California.
