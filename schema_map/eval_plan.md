# Eval plan: hand-off

**For:**
- **The builder session**, which builds the harness in `code/eval/`.
- **The experimenter session**, which runs the experiments below and reports back.

**Read first:** `schema_map/build_approach.md`, especially §7 (policy), §8 (recording), §10 (build order) and §11 (backends), and `schema_map/Schema.md` §5 (rules).

**Status:** every choice below was settled with the user on 2026-12-13. Thresholds marked *(pre-registered)* are fixed **before** any results come in. Don't move them after seeing numbers; if one looks wrong, ask the user.

---

## 0. Current state (updated 2026-12-13): read this first

This section records what was built and decided after the rest of this file was written. **Where it disagrees with §1–§8, this section wins.** The rest is kept unchanged for context.

### 0.1 Status

- **Builder, T0 green** (`build_approach.md` §10 steps 1–4). All offline tests pass: `python -m unittest discover -s code/tests -t code/tests` (115 tests, no model calls).
- **Builder, E1 and E2 applied** (S-7, S-8). Code computes the allocation (`policy.allocate`, check P9), and the production rule reproduces 37/37 (`R1[production]` in `allocation_rules.py`). The P6 tolerance is 0.0, and `plan.md` now asks the model to explain the given allocation and copy metric values exactly. Ranking `max_confirmed_outcomes` per dollar or by raw count gives the same allocation in all 31 such requests.
- **Builder, step 5 built:** the harness in `code/eval/` (§8). Self-test passes: the 37 reference plans scored against themselves give `pair_f1` = 1, every error = 0, `metric_agree` = 1.
- **Vision pre-pass done** (`code/media_pass.py`, 2026-12-13): all 88 files are described and cached in `code/media_cache/descriptions.json`, and all 28 videos have a timeline. It took 103 Haiku 5.5 calls (including the trial, retries and one diagnostic call), 439K input and 120K output tokens, for **$0.10** in total. **E7 is now runnable** with `--variant media=descriptions`.
- **No experiment has run.** The only model run so far is `code/runs/t0-smoke-cli`: 3 cases on the CLI, made **before** the model decision with `claude-opus-5-5`. It is not a baseline.

- **Builder, submission prep done ahead of the final run:** `code/README.md` (the solution README, staged as the zip root `README.md`) and `code/stage_submission.py --run <scored_run_id>`, which builds `submission-stage/` and `code.zip` per SUBMISSION.md: only the scored run's traces, both reports, design docs, no dataset or `.env`, a secret scan that includes the live key's value, and an extract-and-check of the archive. API runs now use 12 cases at once (`api_concurrency`) with SDK retries at 6, which cuts wall time without changing cost. CLI runs stay at 3 processes. `ORCH_DATASET` can point to another dataset folder.

### 0.2 Decisions made after this plan was written

| # | Decision |
| --- | --- |
| S-1 | **Models:** `claude-haiku-5-5` is the default for S2, S3, the judge and the vision pass. `claude-sonnet-5-5` is the ceiling and the only escalation target; nothing higher. `run.py` `ALLOWED_MODELS` enforces this. |
| S-2 | **Refusals:** a case Haiku refuses (`stop_reason` refusal) is re-run from scratch on Sonnet 5.5 (`SETTINGS["escalation_model"]`). Refused by both means the fallback row. Server-side fallbacks are off. Escalations show as `refusal` and `escalate` trace events, `escalated` and `model` in `cases.jsonl`, and per-model lines in `usage.jsonl`. |
| S-3 | **No forced `tool_choice`** on these models (`NO_FORCED_TOOL_CHOICE` in `backends.py`): `tool_choice` is `auto`, and the prompt plus the loop's nudges (`build_approach` §4) make the model end with `submit_plan`. |
| S-4 | **Media content is allowed** through a one-time, cached vision pass: frames about once per second plus every video-segment boundary, no audio. The cache is `code/media_cache/descriptions.json`, and its usage (`media_cache/usage.jsonl`) gets its own section in `usage_report.md`. **E7 is unblocked once the cache exists**, as the variant `media=descriptions`. The judge sees the descriptions whenever the cache exists, in both arms. |
| S-5 | **CLI backend** stays as a dev-only tool. Whether it ships in `code.zip` is undecided. |
| S-6 | **CLI batch cap:** `CLI_BATCH_CAP` in `code/eval/run_eval.py`. It was 15 until E3 and was **raised to 30 on 2026-12-13**: the user confirmed the session limit held (E3 used about 2% of the 5-hour window for the Haiku calls, plus about 2% for the experimenter's own session). Judge calls are checked against the same cap, separately from case-runs. |
| S-7 | **Allocation is computed by code (option A, after E1; amends D5 for allocations only).** `policy.allocate()` runs rule R1 after S2: rank the pairs that are proven, open and not hard-stopped by **value per dollar of past spend** (outcomes per dollar for `cost_per_outcome` and `max_confirmed_outcomes`, net value per dollar for `net_value`), then fund each in order with min(budget left, ad-limit in force, scope room left), skipping an indivisible booking that can't be funded in full. Code fills `allocations` and `unallocated_budget_usd`; the model writes every other field. New gate check **P9**: the plan's allocation equals the code allocation. E1: R1[per_dollar] reproduces 37/37 reference allocations. `max_confirmed_outcomes` ranking per dollar is the user's choice (untested by samples; E5's case_54 watches it). D8 is amended (S-9). |
| S-9 | **D8 amended (fallback rows):** a fallback row carries the code allocation and code-computed metrics and citations (the request, every candidate's reports, and the cap behind each amount), has no creative recommendations or comparisons, and states the failure in its rationale. A templated rationale lists what was funded and why, what was not and why, and notes when the interpretation was unavailable (S2's hard stops then went unchecked). The outcome label stays `fallback`. **New verdict `fallback_code_only`** in `evaluation.md`: the allocation is valid, the written analysis is missing. This supersedes the verdict list in §8 (`pass` / `pass_with_repair` / `fallback_code_only` / `fail`). Every sample's fallback row passes P1–P9 and carries the reference allocation. |
| S-10 | **Code citations are merged into every plan (E3 finding 1):** `complete_plan()` takes the union of the model's `evidence_refs` and `code_evidence()`, deduplicated by `source_id`, keeping the model's `detail` where both cite an ID. `code_evidence()` covers the request, every candidate's outcome and secondary reports, and the record behind each amount. Offline on the E3 plans: recall 0.5635 → 0.9207, precision 0.8156 → 0.8731. All 37 reference plans and all 10 E3 plans still pass G3. `plan.md` tells the model which citations code adds; deliveries, comparisons, video segments and ads stay with the model. |
| S-11 | **Creative recommendations only when asked (E3 finding 2):** `plan.md` says to write `creative_recommendations` only when the interpretation's `asks` includes `test`, `creative_edit` or `new_creative`, or when a specific creative detail changes which placement is funded; otherwise `[]`. This is a prompt rule only (user's choice): code does not clear the field. In the 37 references, creative recommendations appear exactly when comparisons do. |
| S-12 | **CLI `StructuredOutput` wrapper unwrapped (E3 finding 3):** when the CLI model wraps its reply as one call to `StructuredOutput` with the real `tool_calls` inside, `CliBackend` uses the inner list and marks the turn's text `[cli: unwrapped a StructuredOutput wrapper]`. CLI only; the API path is unaffected. |
| S-13 | **E6, E8 and E9 rules rewritten before any of them ran** (user-approved 2026-12-13). S-7/S-8 fix `pair_f1`, `amount_err` and `metric_agree` at 1.0 on labelled sets, so the original rules could not fail (E8, E9) or could not pass (E6). New pre-registered rules, implemented in `run_eval.rule_vs_baseline`:<br>• **E6:** adopt few-shot only if `evidence_recall` or judge Reasoning beats the E4 spread, without a rise in `violations_first_submit`. Few-shot needs no retriever: examples are the nearest dev25 plans by objective and success event.<br>• **E8:** fail (overfitting) if held-out drops by more than the E4 spread on `evidence_recall`, `comparison_agree` or judge Reasoning.<br>• **E9:** pass if `harness_errors` = 0, there is no fallback, and each case's API `evidence_recall` and `comparison_agree` fall within that case's CLI range in E4.<br>**E4 should run with `--judge`**, so it is also the judged baseline for E6, E7 and E8. |
| S-14 | **Judge retry and judge stop fixed (E4 findings 3 and 6, recommendations 5 and 6b).** A judge retry is now a **fresh call**: the original message plus a plain note that the previous reply was rejected and nothing was recorded, naming the invalid fields and listing all seven fields. It allows up to 3 attempts, and prose or parse-error replies are retried the same way; each retry is logged as a `judge_retry` trace event. `run_eval.judge_step()` catches `UsageLimitError` while judging: verdicts written so far are kept, results are written, and the run stops. E4 recommendations 1–4 and 6a are not applied yet. Recommendations 1–2 would run as variants against E4. |
| S-15 | **One database connection per thread (E5 finding 1, a blocker).** One SQLite connection was shared by every worker thread. With 3 threads, 10 of 160 builds came out silently different and 13 raised; with 12 threads, 34 and 26. E5's case_59 was planned on a case file whose `ads` list was empty. `db.default_db()` is now thread-local, `run_batch` no longer passes the main thread's DB to workers, and SQLite's same-thread check is on, so any cross-thread use raises instead of corrupting. Tests: 3 and 12 threads build identical case files to serial builds, and a shared connection raises. E3 and E4 case files match single-thread rebuilds, so the E4 baseline stands. |
| S-16 | **Indivisible blocks: best projected total (E5 finding 2; amends S-7, user-approved).** When the ranked pairs include an indivisible block, `allocate()` replays R1's own fill over every order of the ranked pairs (at most 8) and keeps the order with the largest projected total (sum of amount x value per dollar). Ties keep R1's plain order, divisible-only cases are unchanged, and the brief and fallback rationale carry a `block_choice` note. It still reproduces 37/37 references and changes exactly the 10 scored `max_confirmed_outcomes` cases E5 found (case_54, 63, 197, 247, 307, 308, 440, 477, 520, 586), each to the experimenter's best allocation. case_54 now books ad_41's $150 block (11 projected orders) instead of ad_42's $71 block (7). |
| S-17 | **Test prices force a proposed test only when a test is asked (E5 finding 3).** P8's "prices given" now also requires `test` in S2's `asks` (and so does repair's default cost). `interpret.md` says a signed booking or block price is not a test price. No E3 or E4 case changes: their only test prices (case_636) come with `test` in `asks`. Also: `harness_errors` counts an exception that caused a harness fallback once, not twice. |
| S-18 | **Plan for the rest of the run, set by the session budget (user decision 2026-12-13, after the E5 re-run passed; about 40% of the 5-hour window left).**<br>• **Keep E4 as the baseline.** The prompt edits since E4 (S-16, S-17, and the `fits_deadline` line below) touch only indivisible blocks, booking prices and test result dates, none of which occur in dev10. Each later summary notes the prompt-hash difference.<br>• **`fits_deadline`** stays measured against the request's own result date. `plan.md` now says to flag in the rationale a result date that falls after the decision deadline. The judge prompt is unchanged, for comparability.<br>• **E7:** run dev10 × 1 with `--judge` (10 + 10 calls) instead of × 2, against E4's 3-repeat spread. This is a documented deviation.<br>• **E6 skipped** for budget: the lowest value, and few-shot adds input tokens to every API call.<br>• **E8 replaced by E10:** the same held-out 12 cases, run on the API (credits, not session time).<br>• **E11 skipped:** E10's usage gives the cost projection for E12.<br>• **The exception-constraints variant (§0.7) is deferred to future work, not built before submission.** The README lists it as a known limitation.<br>Order: E7 → 💳 E9 → 💳 E10 → 💳 E12 → verdicts → `stage_submission.py`. The API steps need no Claude session: `python code/run.py --set scored` runs in any terminal. |
| S-19 | **After E9 (pass once the harness bug is fixed):**<br>• E9's range check compared 4-decimal-rounded means with E4's unrounded min/max; it now allows 5e-5. Re-checked on E9's saved metrics: **pass**, no re-run needed.<br>• Bare arm IDs (E4 recommendation 3, which recurred on the API in case_01) are now required by `plan.md` and by the `arms` field description in the tool schema.<br>• E10 now also applies E8's held-out rule (S-18) and prints the cost projection.<br>• E9's measured API cost was $0.0050 per case, which projects about $2.5 for 500 cases plus the judge slice.<br>**Next, 💳 E10:** `python code/eval/run_eval.py --exp E10 --backend api --cases holdout12 --judge --baseline code/eval/results/E4_20261213-1511 --confirm-api` (12 cases plus 12 judge calls, about $0.12). |
| S-20 | **After E10** (the held-out rule printed fail, but the experimenter traced the recall drop to case mix, not overfitting). Applied before E12:<br>• **`test` in S2's `asks` needs a quote from the question** (`test_quote`, checked in code). Without one, `test` is dropped, including on the salvage path. This fixes E10's spurious tests in case_22 and case_29.<br>• The judge's score fields are described as integer 1–5 only, against E10's retries in 5 of 12 judge calls.<br>• `plan.md` says to cite the brief by its campaign ID, not its file name.<br>• `run.py --usage-report` includes the judge section.<br>E10 cost projection: about $2.0 for 500 cases plus about $0.2 for the judge slice. |
| S-8 | **P6 tolerance is 0.0 (E2):** a plan's metric value must equal the code value after 2-decimal round-half-to-even (476/476 reference values). `plan.md` tells the model to copy metric values, not recompute them. |

### 0.3 Order of work now

1. ~~💳 Vision pass~~: **done** (see §0.1). Re-running `python code/media_pass.py --max-usd 1.00` sends only files whose content, model or prompt changed.
2. **Experimenter:** E1–E4 are done, and E5 passed on re-run (`E5_20261213-1608`, tag `E5-probe`). **Next: E7** on tag `E7-ready`: `python code/eval/run_eval.py --exp E7 --backend cli --cases dev10 --variant media=descriptions --judge --baseline code/eval/results/E4_20261213-1511`. Then the API steps per S-18. E6, E8 and E11 are skipped (S-18). Keep summaries lean: no extra offline analysis unless a rule fails.
   `python code/eval/run_eval.py --exp E4 --backend cli --cases dev10 --repeats 3 --judge`
   That is 30 case-runs plus 30 judge calls, each within the cap of 30. Then E5 (`--cases probe8`), E6 (`--variant few_shot=2 --repeats 2 --judge --baseline <E4 dir>`), E7 (`--variant media=descriptions --repeats 2 --judge --baseline <E4 dir>`) and E8 (`--cases holdout12 --judge --baseline <E4 dir>`), using the rules in S-13 and §6. Then the exception-constraints variant (§0.7) against the E4 baseline.
   - E4 is the first baseline with S-10 and S-11, so its evidence and creative numbers are not comparable with E3's.
   - **E7's rule needs judge scores in both arms.** Either run E4 with `--judge`, or run a `media=off` arm with `--judge` as E7's baseline. Either way it needs the cap at 30.

### 0.4 Commands (these replace §8's `python -m code.eval.run_eval`)

Run from the repository root. The code uses flat imports from `code/`, because a package named `code` would shadow Python's standard-library module.

| What | Command |
| --- | --- |
| Experiments | `python code/eval/run_eval.py --exp E3 --backend cli --cases dev10` (more examples in its docstring) |
| Variants | `--variant few_shot=2` (or `on`/`off`), `max_turns=N`, `effort=low\|medium\|high`, `media=descriptions\|off` |
| Score a run | `python code/eval/score_t1.py --run <run_id>`; `--self-test` |
| Judge | `python code/eval/judge.py --run <run_id> --backend cli --cases dev10` |
| Verdicts | `python code/eval/verdicts.py --run <run_id>` → `evaluation/evaluation.md` |
| E1 / E2 directly | `python code/eval/offline/allocation_rules.py --cases dev25`; `python code/eval/offline/tolerance.py` |
| One-off cases | `python code/run.py --backend cli --cases case_01,case_12` |

### 0.5 Facts the experimenter needs

- **CLI setup checks passed** (2026-12-13, CLI 2.1.346, the VS Code extension's binary): signed in through claude.ai, the fake-key test passed, and `--json-schema` works and is on.
- **G3 has three checks beyond `build_approach` §7.2:**
  - P4 enforces "indivisible booking / No partial placement" ad-limits.
  - P6 requires a `decision_metrics` row for every funded pair.
  - P7 also accepts the campaign's peer ads and deliveries, the campaign ID (citing the brief) and media paths.
  - The P6 tolerance is 0.0 (`policy.P6_TOLERANCE`, S-8), exact after 2-decimal round-half-to-even. `check_plan(..., p6_tol=...)` still accepts an override.
- **Reading fallbacks:** since S-9 a fallback row has a correct allocation, so `pair_f1` and `amount_err` stay high on fallback cases. Judge model failures by the outcome labels, `violations_first_submit` and the `fallback_code_only` count, not by the allocation metrics.
- **`harness_errors`** counts rung-4 exceptions, `harness_error` events and fallbacks caused by backend errors. CLI parse failures are reported separately as `cli_parse_failures`; the E3 rule uses both, as written.
- **`prompts/plan.md`** gained one line before any experiment: cite the campaign ID as the cap source of a brief-bounded scope (D10). E5's case_38 check relies on it.
- **Settled by E1:** net value is ranked per dollar (37/37), not by its absolute value (36/37). See S-7.
- **Results:** `run_eval.py` creates `code/eval/results/<ID>_<YYYYMMDD-HHMM>/` with `config.json`, `metrics.json` and a draft `summary.md`, including the result against the rule. The experimenter fills in the recommended change.
- **Rules unchanged from §6–§7:** never edit `code/` outside `code/eval/results/`; never change a threshold; never run anything marked 💳 without the user's go-ahead.
- **Logging:** append to the same root `log.txt` per `AGENTS.md`, naming the parent agent, and only for turns that change files or settle a decision.

### 0.7 Planned after E4: the exception-constraints variant (decided 2026-12-13, not built)

**Why.** Plain R1 has no way to honour an exception. A scan of the questions found no money-split exceptions: "reserve", "first book … up to the cap" and per-arm test prices all match R1, and so do the 5 samples that use that wording. The exceptions that do occur change **which pairs may be funded**: an ad-limit whose text sets a creative requirement the ad may not meet (for example case_303: "The paid unit accepts exactly one image… a real hand holding the dark-red case"), or a question that rules a pair out. A loose keyword count finds 52 scored cases where R1 funds a pair whose in-force ad-limit states a creative requirement.

**Rejected alternative:** routing requests to a model-decided money split. A router would misroute R1-compatible wording, give arithmetic back to Haiku, and the labelled samples contain no exception, so no comparison could show a benefit.

**Design (the model interprets, code computes):**
- S2 gains typed constraints that `allocate()` obeys, each with a quote G2 checks:
  - **exclusions** `{ad_id, scope_id, reason, quote}`: a creative that breaks its placement requirement, judged against the cached vision descriptions (`media_cache`), or a pair the question rules out
  - **per-pair caps or minimums** stated in the question
  - **`unsupported_instruction`** with a quote: R1 still runs, the rationale says what was not applied, and the evaluation flags the case
- Built as a **variant flag, off by default** (`--variant constraints=on`), so both arms run from one code version. A `Labeled_allocation` branch may be used while developing it, but it merges back as the flag.

**How it will be judged:**
- **Baseline:** E4 (plain R1), not E3.
- **Regression guard:** the 37 labelled samples must stay 37/37 exact.
- **Benefit:** a new probe set of about 8–10 scored cases, chosen from those 52 **before** any run (include case_303 and case_638). No reference plans exist for them, so it is scored with the T2 judge, the §4.2 invariants and a manual review.
- The decision rule is written down before the run.

### 0.6 Reading list for the experimenter

`AGENTS.md`, `problem_statement.md`, all of this file, `build_approach.md` §7, §8 and §11.5–§11.6, `Schema.md` §5, the docstrings of `code/eval/run_eval.py` and `code/eval/score_t1.py`, and `code/eval/results/README.md`.

---

## 1. Decisions

| # | Decision |
| --- | --- |
| E-D1 | **Split:** the 37 labelled samples become **dev 25** and **held-out 12** (§3). Tune only on dev. Run held-out only to confirm a chosen configuration. |
| E-D2 | **Verdicts for `evaluation.md`:** all 500 scored cases get a deterministic code verdict. An LLM judge (§5) reviews only a slice through the API: every `repaired` and `fallback` case, plus 50 random cases (seed 13). |
| E-D3 | **Two sessions:** the **builder** builds `code/` and `code/eval/` and passes T0. A separate **experimenter** runs §6. It doesn't edit `code/`; it writes only under `code/eval/results/`. The builder reads those results and applies the changes. |
| E-D4 | **CLI volume:** the first CLI batch is **≤ 15 case-runs**. If the user's session limit holds, later batches may go up to **≤ 30 case-runs**. Stop and report after every batch. A usage-limit message stops everything. |
| E-D5 | **The CLI only proves the structure works.** The **API decides.** CLI results are directional. Any change that affects final quality is confirmed on the API before the full run, and **every API run needs the user's go-ahead**, because it spends credits. |

---

## 2. Three tiers of checks

| Tier | What it checks | LLM calls | Where |
| --- | --- | --- | --- |
| **T0: invariants** (= `build_approach.md` §10, steps 1–4) | The case file reproduces the samples (spend and outcomes 266/266; cited reports 269/269 and 270/270); all 37 `sample_output` rows parse into `FinalPlan`; G3 accepts all 37 reference plans with **0** violations; unit tests for the D7, D9 and D10 paths and for every rung of the except ladder; loop tests on a scripted fake backend | none | builder, before any experiment |
| **T1: scoring against the reference** | §4 metrics, comparing a generated plan with `sample_output.csv` | none to score | experimenter |
| **T2: judge** | Grades the free-text fields on a rubric (§5) | 1 per case | experimenter (CLI on dev); final slice on the API |

**Nothing in §6 runs until T0 is fully green.** A failure in T0 means the plumbing is wrong, and LLM results would be meaningless.

---

## 3. The case sets (fixed; don't reshuffle)

Profiled with `schema_map/scripts/19_sample_profile.py`. In the samples, 34 cases are `cost_per_outcome`, 2 `net_value` and 1 `max_confirmed_outcomes`.

**`dev10`: the first-run set, a subset of dev.** Chosen to cover the hard paths:

| Case | Why |
| --- | --- |
| case_01 | A/B test analyzed, video segment cited, test proposed, partial spend |
| case_03 | `max_confirmed_outcomes`, a $0-cap scope |
| case_06 | Funnel trap (form submission vs confirmed download), full spend |
| case_11 | `>=` secondary limit |
| case_12 | `net_value` with `outcome_value_usd`, full spend |
| case_13 | Nothing allocated; a pending result settles before the deadline (revisit) |
| case_16 | 3 allocations sharing one scope's room |
| case_24 | NULL vs measured zero on the secondary metric |
| case_30 | Creative edit plus a proposed test |
| case_636 | Proposed test with cost and feasibility fields |

**`dev25`** = dev10 + case_02, 05, 07, 08, 09, 14, 15, 17, 19, 20, 21, 23, 25, 31, 35.

**`holdout12`** = case_04, 10, 18, 22, 26, 27, 28, 29, 32, 33, 34, 637. This set includes one of each rare type:
- `net_value`: case_27
- an analyzed A/B test: case_32
- feasibility fields: case_637
- `>=` with a $0 cap: case_29
- video with nothing allocated: case_34
- 3 allocations at full spend: case_26

**`probe8`: unlabelled scored cases** for rules the samples never exercise. There's no reference, so they're checked with T1-invariants (§4.2) and the judge only.

| Case | Exercises |
| --- | --- |
| case_59, case_145 | Incentive cases: value per outcome comes from `ad_limits.reason` (§5.6 of Schema.md) |
| case_36, case_44 | Value per outcome stated per ad in the question text |
| case_54 | `max_confirmed_outcomes` (30 scored cases, 1 sample) |
| case_219 | `ab-test_219` with an ineligible delivery excluded (D9) |
| case_38 | Eligible scope with no cap and no ad-limit (`scope_329`, D10) |
| case_50 | Multi-version ad-limit; strict rule gives `ad-limit_10` at $47 (D7) |

**`api3`: the API smoke set** = case_01, case_12, case_16, all from dev10.

---

## 4. T1 metrics

### 4.1 Against the reference (labelled sets)

| Metric | Definition |
| --- | --- |
| `pair_f1` | F1 between the funded (ad, scope) sets of the generated and reference plans. Both empty = 1.0. |
| `amount_err` | Σ \|generated − reference\| over the union of pairs, ÷ `budget_usd` |
| `unalloc_err` | \|generated − reference\| `unallocated_budget_usd`, ÷ `budget_usd` |
| `metric_agree` | Over reference `decision_metrics` rows matched by (ad, scope): the share whose primary and secondary value (within P6 tolerance), status and `meets_limit` all match |
| `evidence_recall` / `evidence_precision` | Over the sets of `source_id` |
| `comparison_agree` | Analyzed tests: `comparison_id` and arms match. Proposed: the count matches, `comparison_id` is null, and `fits_budget`/`fits_deadline` equal the reference where it has them. |
| `creative_count_delta` | \|generated − reference\| count of creative recommendations (the content goes to T2) |

### 4.2 Invariants (every set, including probe8 and the 500)

| Metric | Definition |
| --- | --- |
| `violations_first_submit` | P1–P8 violations on the first `submit_plan`. Measures how well the prompt works, before the gate steps in. |
| `outcome_label` | `accepted` / `accepted_after_retry` / `repaired` / `fallback` (build_approach §7.3) |
| `harness_errors` | Exceptions in rung 4 of the except ladder, CLI parse failures, timeouts. Each is a bug or protocol problem, not model quality. |
| `value_source_ok` | net_value cases only: the value per outcome used matches its source (CSV, question text or the `reason` text), as computed by code |
| `cost` | Model calls, S3 turns, tool calls and wall time per case. Tokens only for `backend=api`. |

### 4.3 How to compare *(pre-registered)*

- **Order of importance:**
  1. `harness_errors` = 0
  2. no `fallback` caused by the harness
  3. `pair_f1`
  4. `amount_err`
  5. `metric_agree`
  6. `evidence_recall`
  7. T2 score
  8. cost
- **When a difference counts:** only if it is **bigger than the spread between repeats** of the baseline (from E4) on the same cases. Otherwise the variants tie, and the cheaper or simpler one wins.

---

## 5. T2 judge

- **Rubric:** the problem statement's three checks, each scored 1–5 with a one-line reason:
  - **Evidence:** the right brief and records, from the correct scopes, visible at `as_of`.
  - **Reasoning:** metrics from the right records; creative claims follow from the evidence; a proposed test answers the question and addresses cost and timing.
  - **Decision:** follows the objective; respects eligibility, budget and the secondary limit.
- **Output:** the `JudgeVerdict` Pydantic model: three scores, `verdict: Literal["pass", "weak", "fail"]`, and reasons.
- **What the judge sees:** the request, the brief, the case-file summary, the generated plan and the G3 policy report. On labelled sets it also sees the reference plan.
- **What it doesn't judge:** the numbers. T1 and G3 already check those, so the judge focuses on the free text.
- **Prompt:** `code/eval/prompts/judge.md`, kept byte-identical across runs.
- **Backend:** `cli` during the experiments; `api` for the final slice (E-D2).
- **Usage reporting:** judge API calls go in their own section of `usage_report.md`, separate from the generation totals.

---

## 6. Experiments, in order

**For every experiment:**
- Stop after each batch and write results (§7).
- The `api` steps (marked 💳) need the user's explicit go-ahead first.

| ID | What | Backend | Cases × repeats (case-runs) | Pass / decision rule *(pre-registered)* |
| --- | --- | --- | --- | --- |
| **E0** | T0 invariants | none | all 37 | All green. Otherwise the builder fixes it before anything else. |
| **E1** | Allocation rule, offline (see below) | none | dev25 to choose, holdout12 to confirm | Pick the best rule by §4.3 order on dev25, then report it on holdout12. **If one rule reproduces all 37 reference allocations exactly, stop and ask the user** whether to move allocation into code. That would revisit D5. |
| **E2** | P6 tolerance and rounding, offline | none | all 37 | Use the smallest tolerance at which G3 still accepts 37/37 reference plans; record the rounding rule. |
| **E3** | **Pilot:** does the structure work? | cli | dev10 × 1 (**10**) | Pass if all of these hold:<br>• `harness_errors` = 0<br>• every case writes a valid row<br>• no `fallback` caused by the harness<br>• CLI protocol parse failures ≤ 1 per case on average<br><br>Report the outcome labels and `pair_f1` as information only. **Stop. The user confirms the session limit held** before any 30-run batch. |
| **E4** | Baseline and its spread | cli | dev10 × 3 (**30**) | Record the mean and range of every §4 metric. This spread is the bar for every comparison afterwards. |
| **E5** | Probe the untested rules | cli | probe8 × 1 (**8**) | Pass if all of these hold:<br>• `value_source_ok` on case_59, case_145, case_36 and case_44<br>• case_219 pools only eligible deliveries<br>• case_38 is bookable and cited to the brief budget<br>• case_50 uses `ad-limit_10`<br><br>Any failure is a build bug: report it to the builder. |
| **E6** | Variant: few-shot examples on vs off | cli | dev10 × 2 (**20**) | Adopt only if it beats the E4 spread on `pair_f1` or `metric_agree` without making `violations_first_submit` worse. |
| **E7** | Variant: media content vs metadata only | cli | dev10 × 2 (**20**) | **Blocked:** the user must first decide whether media content may be sent (build_approach §9). If allowed, adopt only if the T2 Reasoning score rises on case_01, case_30 and case_34 without a drop on the others. |
| **E8** | Confirm on held-out | cli | holdout12 × 1 (**12**) | The chosen configuration must stay within the E4 spread of its dev10 numbers. A clear drop means overfitting: report it and don't adopt. |
| **E9** 💳 | API wiring and parity | api | api3 × 1 (**3**) | Pass if all of these hold:<br>• `harness_errors` = 0<br>• tool-call plumbing works<br>• per-case `pair_f1` is within the E4 range of the CLI baseline for those cases<br><br>A large gap means the CLI is misleading the experiments. Report it before going on. |
| **E10** 💳 | API on held-out: the deciding quality check | api | holdout12 × 1 (**12**) | The user decides go or no-go for the full run on these numbers (E-D5). |
| **E11** 💳 | Optional cost projection | api | 20 scored cases (seed 13) | Project the full run's tokens, cost and outcome labels. The user approves the budget. |
| **E12** 💳 | Full run and evaluation | api | 500 scored, plus the judge slice (E-D2) | Produces `output.csv`, `evaluation/evaluation.md` and `usage_report.md`. Check: header, 500 case IDs, compact JSON, LF. |

**E1 candidate rules to test**, as plain functions over the case file:
- **R1:** rank the passing pairs (P3) by cost per outcome, or net value per dollar, or outcomes for `max_confirmed_outcomes`; fill each in rank order to its room (P4).
- **R2:** fund only the single best pair per scope, filled to its room.
- **R3:** R1, but skip any pair worse than the scope's best by more than X%.
- **Anything else the 37 references suggest.** Describe it in the results.

**Ordering:**
- E1 and E2 can run as soon as E0 passes. They're free and feed the prompt.
- E3 → E4 → E5 run in that order.
- E6, E7 and E8 come only after E4.
- E9 can run any time after E3 if the user wants the API wiring proven early.

---

## 7. Results format (experimenter → builder)

**Location:** `code/eval/results/<ID>_<YYYYMMDD-HHMM>/`
- **`summary.md`:**
  - the configuration: backend, model, prompt file hashes, variant flags, `run_id`
  - the cases and repeats
  - a table of each metric per case, plus mean and range
  - the outcome labels
  - harness errors, with trace pointers
  - **the result against the pre-registered rule: pass, fail or tie**
  - a **recommended change** for the builder, or "none"
- **`metrics.json`:** the same numbers, machine-readable.
- **Pointers** to `code/runs/<run_id>/` (traces, usage, policy). Don't copy the traces.

**Rules for the experimenter:**
- Never edit `code/` outside `code/eval/results/`.
- Never change a threshold.
- Never run anything marked 💳 without the user's go-ahead.

---

## 8. What the builder builds in `code/eval/`

```
code/eval/
  run_eval.py     python -m code.eval.run_eval --exp E4 --backend cli --cases dev10 --repeats 3 [--variant few_shot=on]
  sets.py         the fixed case sets of §3 (dev10, dev25, holdout12, probe8, api3)
  score_t1.py     §4 metrics; reads plans from code/runs/<run_id>/ and references from dataset/sample_output.csv
  judge.py        §5 judge; JudgeVerdict model; uses backends.py (same --backend switch)
  verdicts.py     deterministic verdict per scored case for evaluation.md (E-D2), plus the judge slice
  offline/        E1 allocation rules and E2 tolerance, with no LLM
  prompts/judge.md
  results/        experimenter output (§7)
```

**What `run_eval.py` must do:**
- Write a configuration snapshot and `run_id` before starting.
- Enforce the E-D4 cap: refuse to start a CLI batch larger than the allowed number of case-runs. The allowed number is a setting the user raises from 15 to 30.
- Stop the batch on a usage-limit message (build_approach §11.5).
- Refuse to run `--backend api` unless given `--confirm-api` (the 💳 rule).

**Each `evaluation.md` verdict contains:** the case_id, the verdict (`pass` / `pass_with_repair` / `fail`), the reason, and the relevant steps: S1 sets, S2 flags, S3 turns and tool calls, the G3 result, any repair. It adds the judge's verdict where the case is in the slice. This follows SUBMISSION.md: "one verdict per scored case with its reason and relevant steps".
