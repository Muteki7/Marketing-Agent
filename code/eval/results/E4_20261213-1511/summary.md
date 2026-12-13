# E4 results: baseline and its spread (judged)

## Configuration

- Experiment E4 (eval_plan §6, run per §0.3 with `--judge`, S-13)
- Command: `python code/eval/run_eval.py --exp E4 --backend cli --cases dev10 --repeats 3 --judge`
- Backend: cli (claude.ai subscription, no API credits); model `claude-haiku-5-5` for S2, S3 and the judge; no escalations
- Cases: dev10 × 3 repeats = 30 case-runs plus 30 judge calls (cap 30 each)
- Variants: none (few_shot 0, media descriptions off for generation; the judge sees the media cache, S-4)
- Prompt hashes: `prompts/interpret.md` 3be17f2944db, `prompts/plan.md` c620e6531806, `eval/prompts/judge.md` cfb154ac9575
- Code: git 037f099 with uncommitted builder changes (S-10 to S-13, submission prep), so `code dirty: True`. The prompt hashes above pin the prompts; the git hash alone does not pin the code.
- Runs: `code/runs/E4-20261213-1511-r1`, `-r2`, `-r3` (traces, usage, policy; judge output under `judge/`)
- Checks before the run: 120 unit tests OK; `score_t1 --self-test` passed
- Extra analysis: `analysis_e4.py` → `analysis_e4.json` (no model calls)
- First baseline with S-10 (merged code citations) and S-11 (creatives only when asked), so its evidence and creative numbers are not comparable with E3's (§0.3).

## Result against the pre-registered rule

**Recorded.** E4's rule is "record the mean and range of every §4 metric"; this spread is the bar for E6, E7, E8 and E9 (§4.3, S-13). There is no pass/fail rule. The batch ran to the end with no usage-limit message.

## Baseline: mean and spread across repeat means

| Metric | Mean | Min | Max | Spread (the bar) |
| --- | ---: | ---: | ---: | ---: |
| pair_f1 | 1.0 | 1.0 | 1.0 | 0.0 |
| amount_err | 0.0 | 0.0 | 0.0 | 0.0 |
| unalloc_err | 0.0 | 0.0 | 0.0 | 0.0 |
| metric_agree | 1.0 | 1.0 | 1.0 | 0.0 |
| **evidence_recall** | **0.9082** | 0.8930 | 0.9372 | **0.0442** |
| evidence_precision ¹ | 0.9013 | 0.8877 | 0.9110 | 0.0233 |
| comparison_agree | 1.0 | 1.0 | 1.0 | 0.0 |
| creative_count_delta ¹ | 0.0667 | 0.0 | 0.1 | 0.1 |
| violations_first_submit | 0.0667 | 0.0 | 0.1 | 0.1 |
| harness_errors | 0.0 | 0.0 | 0.0 | 0.0 |
| cli_parse_failures ² | 0.0333 | 0.0 | 0.1 | 0.1 |
| judge_evidence | 4.5556 | 4.4 | 4.6667 | 0.2667 |
| **judge_reasoning** | **3.6630** | 3.5 | 3.8889 | **0.3889** |
| judge_decision | 4.4185 | 4.2 | 4.5556 | 0.3556 |
| model_calls / case | 2.4 | 2.3 | 2.5 | 0.2 |
| s3_turns / case | 1.3667 | 1.3 | 1.5 | 0.2 |
| tool_calls / case | 1.5 | 1.3 | 1.7 | 0.4 |
| seconds / case | 46.02 | 44.32 | 47.51 | 3.19 |

¹ Not in the harness's `across_repeats`; computed by `analysis_e4.py` from `metrics.json` the same way.
² Undercounted: it counts S3 protocol nudges only (finding 4). Counting every case-run parse error gives 0.0667 (range 0.0–0.1).

pair_f1, amount_err, unalloc_err and metric_agree are 1.0 / 0.0 by construction (S-7, S-8). The bars that matter for later variants are **evidence_recall ±0.044**, **judge_reasoning ±0.39** and violations_first_submit ±0.1. Judge means in r1 are over 9 cases (one judge call gave no verdict, finding 3).

## Per case (mean [min, max] over 3 repeats)

| Case | evidence_recall | judge E/R/D per repeat | Reasoning mean | labels |
| --- | ---: | --- | ---: | --- |
| case_01 | 0.974 [0.923, 1.000] | 5/4/5 pass · 4/3/4 weak · 5/4/5 pass | 3.67 | after_retry, after_retry, accepted |
| case_03 | 0.960 [0.920, 1.000] | no verdict · 4/4/4 pass · 4/3/4 weak | 3.50 | accepted ×3 |
| case_06 | 1.000 [1.000, 1.000] | 4/4/5 pass · 4/3/4 weak · 4/3/4 weak | 3.33 | accepted ×3 |
| case_11 | 0.879 [0.864, 0.909] | 5/4/5 pass · 5/4/5 pass · 3/2/4 **fail** | 3.33 | accepted ×3 |
| case_12 | 0.889 [0.857, 0.905] | 5/4/4 pass · 5/3/4 weak · 5/4/5 pass | 3.67 | accepted ×3 |
| case_13 | 0.921 [0.905, 0.952] | 5/4/5 pass · 5/5/5 pass · 5/4/5 pass | 4.33 | accepted ×3 |
| case_16 | 0.870 [0.870, 0.870] | 5/4/4 pass · 4/3/3 weak · 5/4/5 pass | 3.67 | accepted ×3 |
| case_24 | 0.833 [0.818, 0.864] | 4/4/4 pass · 5/4/5 pass · 5/4/5 pass | 4.00 | accepted ×3 |
| case_30 | 0.957 [0.870, 1.000] | 4/3/4 weak · 5/3/4 weak · 4/3/4 weak | 3.00 | accepted ×3 |
| case_636 | 0.800 [0.700, 1.000] | 5/4/5 pass · 5/4/4 pass · 4/4/4 pass | 4.00 | accepted ×3 |

pair_f1 = 1.000, amount_err = 0.000 and metric_agree = 1.000 in every case and repeat.

**Outcome labels (30 runs):** 28 accepted, 2 accepted_after_retry (case_01 r1, r2), 0 repaired, 0 fallback, 0 refusals or escalations. **Judge verdicts:** 19 pass, 9 weak, 1 fail, 1 no verdict.

**Harness errors:** none. Every case-run wrote a valid row.

**Usage (CLI, subscription):** 72 case-run calls and 36 judge calls; 326K output tokens for case-runs and 103K for the judge (input is almost all cache: 1.48M read / 0.61M created for case-runs, 0.67M / 0.58M for the judge). Tokens are recorded but not billed on the CLI.

## Findings

1. **S-10 and S-11 worked.**
   - Evidence recall is 0.908, up from 0.564 in E3, and precision is 0.901, up from 0.816. The E3 offline forecast was 0.921 / 0.873.
   - Creative recommendations: 11 generated over 3 repeats against 9 in the references (E3: 23 against 3).
   - Creatives appear only in the three cases where S2's `asks` include `test` (case_01, 30, 636), matching the references; creative_count_delta is 0.067. The one-off extras are case_01 r3 (2 vs 1) and case_30 r1 (2 vs 1).

2. **The judge's Reasoning score (3.66) is now the weakest dimension.** Of the 10 non-pass verdicts, 9 score Reasoning ≤ 3. They fall into three groups:
   - **(a) The request's computed sub-question goes unanswered in some repeats (4 runs):**
     - case_11 r3 says the percentage-point gap "cannot be computed", though r1 and r2 compute 80.0 − 92 = −12 pp. The judge is right; this is the only fail.
     - case_03 r3 calls the late-order tolerance "not a funding input".
     - case_06 r2 says "I did not compute a pooled figure" for the US+Canada cost per download ($105 / 37).
     - case_12 r2 omits net value per dollar and the reservation order.
     - In each case another repeat answers the same sub-question, so this is model variance, not missing data. Nothing in S2 or plan.md lists these sub-questions: `asks` holds only `fund` / `test`.
   - **(b) Proposed tests with null cost or fit fields (case_01 r2; case_30 in all 3 repeats):**
     - The references for case_01 and case_30 also leave `estimated_cost_usd` and `fits_budget` null, and comparison_agree is 1.0. The judge marks down a style the references use.
     - case_30's Reasoning 3.00 is partly a judge-rubric effect. It should not be chased with structured fields; at most the rationale can say in words why the test can't be costed or timed.
   - **(c) Wrong claims about what a pending result would change (case_16 r2, case_12 r2):**
     - In case_12 r2 the plan implies pending ad_52 could change the plan, but by the judge's per-dollar figures it could not displace ad_53.
     - In case_16 r2, by the judge's reading, the $45 left in scope_93 could go to the pending, cheaper ad_67 instead.
     - I did not recompute either claim. Code could settle this kind of claim (recommendation 2).

3. **The judge is noisy on the CLI:**
   - 11 of 36 judge turns came back in the `StructuredOutput` wrapper, all unwrapped by S-12.
   - 3 were parse errors. Two recovered on retry: case_01 r3, case_16 r3.
   - **case_03 r1 has no verdict.** The first reply put the reason text in the integer `reasoning` field and left out `reasoning_reason`, so validation failed. On the retry the model answered in prose, "The verdict was already recorded…", which is a second parse error.
   - On the CLI the validation-retry does not tell the model that the first call was rejected. Its prose shows it would have scored 4/3/4 weak.
   - Judge parse errors are counted nowhere.
   - Judge variance is part of the judge_reasoning spread: the same plan quality draws 3 or 4.

4. **Protocol slips in case-runs, all recovered:**
   - 11 `StructuredOutput` unwraps: 9 in S2, 2 in S3.
   - 1 S3 malformed-JSON reply (case_16 r3), counted.
   - **1 S2 "no JSON object" reply (case_03 r1), not counted.** `cli_parse_failures` counts only S3 protocol nudges ([score_t1.py:158](../../score_t1.py)); an S2 parse error goes through S2's retry and shows only as `interpret_label = accepted_after_retry`. This is the same gap E3 found with case_12; S-12 fixed the wrapper but not the count.

5. **First-submit violations: one recurring P8 slip.**
   - case_01 r1 and r2 wrote comparison arms as `arm_01 (Boston video, ad_13)` instead of the bare `arm_01`. G3 rejected both, and the retry fixed them (accepted_after_retry).
   - These are the only first-submit violations (0.067 per case).

6. **Harness gaps (no effect on this run's numbers):**
   - `across_repeats` leaves out `evidence_precision` and `creative_count_delta`, though §4/E4 asks for every §4 metric. The generated summary also has no judge columns per case.
   - If a usage-limit message hit during the judge step, `run_eval.py` would crash before writing results. `judge_run` is called outside any `UsageLimitError` handler ([run_eval.py:429](../../run_eval.py)); `run_batch` and `judge.py main()` do handle it.

## Recommended changes for the builder

All are optional before E5, which tests the probe rules, not prose. Changes 1–2 alter quality and should run as variants against this baseline, adopted only if they beat the spread (§4.3). Changes 3–6 are plumbing or prompt-format fixes, safe to apply directly.

1. **Answer the request's computed sub-questions (finding 2a; judge Reasoning).**
   - S2 records the request's explicit computations as a list with quotes, for example `questions: [{quote, kind}]`, such as "largest number of late orders … could tolerate" or "pooled cost per download".
   - plan.md requires the rationale to answer each one with case-file numbers.
   - Better still, code computes the ones it can (pp gap to the limit, pooled cost per outcome, tolerable count under the limit) and hands the values over, the way S-7/S-8 did for metrics.
   - Run it as a variant with `--judge --baseline code/eval/results/E4_20261213-1511`. It counts only if judge_reasoning rises by more than 0.39.
2. **Code-checked pending what-ifs (finding 2c).**
   - For each pending pair that settles before the deadline, code reruns `allocate()` as if it passed at its current primary value, and states whether and how the allocation would change.
   - The model's `decision_rule` and rationale then cite that result instead of guessing.
   - Untested; same variant protocol as change 1.
3. **Bare arm IDs (finding 5).** plan.md and the `comparisons[].arms` field description say each arm is the bare ID (`arm_01`), with descriptions in `finding`. A prompt line, not a code repair, so the outcome label still reflects the model.
4. **Count S2 parse failures (finding 4).** Count `assistant_turn` events with a protocol `error` in S2 and S3 alike, or emit a protocol event from the S2 retry. Optionally report judge parse errors and no-verdicts as `judge_failures`.
5. **Fix the judge retry on the CLI (finding 3).** On a validation error, say plainly that the call was rejected and nothing was recorded, name the bad field, and ask for all seven fields again. Or re-send the original message as a fresh call with that note. A missing verdict leaves a case out of the judge means.
6. **Harness:**
   - Add `evidence_precision` and `creative_count_delta` to `across_repeats`, and judge E/R/D to the per-case table.
   - Wrap the judge step in `run_eval.py` in the `UsageLimitError` handling, so a limit hit while judging writes results and stops as the batch does.

Also: E4's baseline is a dirty tree on 037f099. Committing the current `code/` before E6–E8 would let later runs be pinned to the same code (the user commits).

**Next:** E5 (`--cases probe8`, 8 case-runs, no judge needed by its rule) can run on the current code; none of the changes above affects its checks.
