# Eval plan: hand-off

**For:**
- **The builder session**, which builds the harness in `code/eval/`.
- **The experimenter session**, which runs the experiments below and reports back.

**Read first:** `schema_map/build_approach.md`, especially §7 (policy), §8 (recording), §10 (build order) and §11 (backends), and `schema_map/Schema.md` §5 (rules).

**Status:** every choice below was settled with the user on 2026-12-13. Thresholds marked *(pre-registered)* are fixed **before** any results come in. Don't move them after seeing numbers; if one looks wrong, ask the user.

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
