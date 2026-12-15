# Campaign allocation agent

For each scored marketing request, this solution recommends which ads to fund, where, and how much, with the decision metrics, creative recommendations, A/B comparisons, citations and rationale required by the output contract. It is a prompt chain with deterministic gates: **code builds the evidence and computes the money, the model interprets and writes, code checks.**

## Setup

1. Python 3.10 or later, then `pip install -r requirements.txt`.
2. The kickoff dataset must be at `./dataset` next to `code/`, as in the challenge repository. To use another location, set `ORCH_DATASET` to its path.
3. An Anthropic credential: copy `.env.example` to `.env` and set `ANTHROPIC_API_KEY`, or export the variable. `ant auth login` also works, because the SDK picks up its profile. `.env` is never committed or packaged.

## Reproduce `output.csv` (one command)

```bash
python code/run.py --set scored
```

This writes `./output.csv` (500 rows, the exact header, compact single-line JSON, UTF-8, LF), the traces under `code/runs/<run_id>/`, and `evaluation/usage_report.md`. Then write the per-case verdicts:

```bash
python code/eval/verdicts.py --run <run_id>                 # evaluation/evaluation.md
python code/eval/judge.py --run <run_id> --backend api --slice final --confirm-api   # optional LLM judge slice
```

The vision descriptions of the creatives, which only the judge reads, are shipped in `code/media_cache/descriptions.json`, so reproducing the run makes no vision calls. To rebuild them: `python code/media_pass.py --dry-run`, then `--max-usd 1.00`.

## How a case is solved

| Step | Who | What |
| --- | --- | --- |
| S1 | code (`db.py`) | Builds the **case file** from read-only, parameterized SQL. Only records reported on or before `as_of` count, and the latest snapshot per delivery is used. Primary metrics use `stage='outcome'` rows for the request's success event (funnel rows are excluded); secondary metrics are filtered by name. Counts are pooled, never rates. The ad-limit in force is the latest version effective and reported by `as_of`. Eligibility comes from `case_scopes`, never from city names. |
| S2 | model + gate G2 | **Interprets** the request: what it asks for (fund, test, creative edit, new creative), per-ad values stated in the question, test prices and fees, the date a result is needed, and hard stops in ad-limit texts. Every quote must be an exact substring of its source and every number must appear in its quote; violations get one re-ask. |
| Allocation | code (`policy.allocate`) | **Rule R1:** rank the pairs that are proven (confirmed primary result and a confirmed secondary that meets the limit), open, and not hard-stopped by value per dollar of past spend (outcomes per dollar, or net value per dollar for net-value requests). Fund each in order with min(budget left, ad-limit in force, scope room left). When a ranked pair is an indivisible block, replay the fill over every order of the ranked pairs (at most 8) and keep the largest projected total; ties keep R1's order. R1 reproduces all 37 worked-sample allocations exactly. |
| S3 | model + gate G3 | **Writes the plan** around the given allocation: decision metrics (copied from code values), creative recommendations (only when asked), comparisons, citations and rationale. Read-only drill-down tools: outcome history, ad-limit versions, A/B tests, video segments, media info. |
| G3 | code (`policy.check_plan`) | Checks P1–P9: candidate pairs, open scopes, proven results, caps, budget arithmetic, exact metric values, citations that belong to the case and are visible at `as_of`, well-formed comparisons with test costs, and an allocation equal to the code allocation. A rejected plan gets one retry, then a deterministic repair, then a code-only fallback row. |
| S4 | code | Serializes one CSV row. Pending values are `null` and measured zeros are `0`. |

Code also adds the citations it can state itself (the request, every candidate's reports, and the cap behind each amount) to the model's citations.

## How comparison results are used

- Completed A/B tests that touch the case's eligible deliveries go into the case file with each arm pooled over **eligible deliveries only**. Ineligible deliveries are listed as excluded, and `arm_unbalanced_after_eligibility_filter` flags arms that are no longer spend-balanced.
- Each arm reports spend, qualifying outcomes, the primary metric, the secondary counts and rate, and whether it meets the limit, so the plan can report both metrics for both arms.
- The prompt credits a specific element only when the test isolates it, and weakens the conclusion when the arms are unbalanced.
- A proposed test names its arms, what changes, what stays fixed, and a decision rule on both metrics. When the request gives prices, it carries `estimated_cost_usd`, `available_for_test_usd` (the budget left after rollout, given by code) and `fits_budget`, plus `fits_deadline` when a date is given. Test costs never reduce `unallocated_budget_usd`.
- Video timestamps come from `video_segment_metrics` (milliseconds from the start of the original video). The planning model does not see what is on screen: experiment E7 tested adding the cached vision descriptions and did not adopt them, so S3 runs with `media_descriptions: false`. Only the judge reads them.

## How the evaluator reviews decisions

- **T0 invariants** (`python -m unittest discover -s code/tests -t code/tests`, no model calls). The case file reproduces the samples' spend and outcomes (266/266) and cited report versions (269/269, 270/270). G3 accepts all 37 reference plans. Every exception path, loop path and policy check is unit-tested.
- **T1 scoring** (`code/eval/score_t1.py`) against the 37 reference plans: pair F1, amount and unallocated error, metric agreement, evidence recall and precision, comparison agreement, and creative-count delta. Every run also reports invariants: first-submit violations, outcome labels, harness errors, value-source checks and cost.
- **T2 judge** (`code/eval/judge.py`) grades Evidence, Reasoning and Decision from 1 to 5 on the free-text fields.
- **`evaluation/evaluation.md`** (`code/eval/verdicts.py`): one deterministic verdict per scored case.
  - G3 is re-run on the written row against the case rebuilt at `as_of`, and the result is grouped into Evidence (citations), Reasoning (metrics, comparisons) and Decision (eligibility, caps, budget, secondary limit).
  - Verdicts: `pass`, `pass_with_repair`, `fallback_code_only` (the allocation is valid, the written analysis is missing) or `fail`.
  - Each verdict lists the steps: S1 sets, S2 flags, S3 turns and tool calls, G3 attempts, repairs. The judge verdict is added for the slice of every repaired or fallback case plus 50 random cases.
- The experiments behind each design choice are in `code/eval/results/`, and the plan they follow is `schema_map/eval_plan.md`.

## Models, cost and nondeterminism

- **Models:** `claude-haiku-5-5` for interpretation, planning, the judge and the vision pass (whose cached descriptions feed only the judge). A case the model refuses is re-run from scratch on `claude-sonnet-5-5`; no other model is used.
- **Cost:** `evaluation/usage_report.md` lists calls, input, output and cache tokens, and estimated cost per model and per request for the run that produced `output.csv`. The one-time vision pass cost about $0.10.
- **What is deterministic:** the case file, the allocation and unallocated budget, the decision-metric values, the code citations, gate decisions, repairs and fallback rows. Re-running gives the same money and metrics.
- **What can change:** the model's text (rationale, findings, creative recommendations, its own citations) can differ between runs. Sampling parameters are not available on these models. S2's reading of hard stops can occasionally change which pairs are eligible.

## Layout

```
code/
  run.py          batch runner: request CSV -> output.csv, traces, usage report (settings at the top)
  schema.py       Pydantic models (case file, interpretation, output columns, tool args)
  db.py           read-only data access and the S1 case file
  policy.py       allocation rule R1, gate G3 (P1-P9), repair, fallback rows
  tools.py        tool handlers and their registry
  loop.py         S2 and S3 loops, dispatch, recorder
  backends.py     Claude API backend (and a dev-only CLI backend)
  media_pass.py   one-time cached vision descriptions of the creatives
  prompts/        interpret.md, plan.md, vision.md
  media_cache/    descriptions.json (shipped) and usage.jsonl
  eval/           T1 scorer, judge, verdicts, experiment driver, offline E1/E2, results/
  tests/          offline tests
  runs/<run_id>/  traces of the scored run: traces/, usage.jsonl, policy.jsonl, cases.jsonl
evaluation/       evaluation.md, usage_report.md
```

**Known limitation, deliberately deferred:** R1 has no way to honour a request-specific exception. The planned fix, typed exclusions and caps read by S2 that `allocate()` obeys, run as a variant against the E4 baseline, is designed in `schema_map/eval_plan.md` §0.7 but was not built before submission. Today:

- A creative requirement in an ad-limit text excludes a pair only when S2 records it as a hard stop.
- A shared cap across two ads that is stated only in the question is not applied, and G3 does not check it. In the submitted run, 9 of the 18 requests with such a cap are over it by $15 each, and their verdict is still `pass` (`python docs/check_shared_caps.py` in the repository lists them).

`backends.py` also contains a CLI backend (`--backend cli`) used during development to run experiments on a personal Claude subscription. It is not used to produce `output.csv`, and `api` is the default.
