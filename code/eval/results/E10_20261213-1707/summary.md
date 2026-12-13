# E10 results: held-out 12 on the API (💳, user-approved), with the judge

## Configuration

- Command: `python code/eval/run_eval.py --exp E10 --backend api --cases holdout12 --judge --baseline code/eval/results/E4_20261213-1511 --confirm-api`
- Backend: **api**; model `claude-haiku-5-5` for S2, S3 and the judge; no variants
- Cases: holdout12 × 1 = 12 case-runs plus 12 judge verdicts
- Code: tag **`E10-ready`** (12cba0d), clean tree; includes S-19 (E9 range-check tolerance, bare arm IDs, E10 applies E8's rule). 129 unit tests OK before the run.
- Run: `code/runs/E10-20261213-1707-r1`; judge under `judge/`
- Prompt hashes: per `config.json`. `interpret.md` and `plan.md` differ from E4 (S-16, S-17, S-18 `fits_deadline` line, S-19 bare arm IDs); `judge.md` is unchanged.
- **Baseline caveat:** the comparison is held-out on the API against dev10 on the CLI, so it mixes different cases, a different backend and slightly different prompts (S-18).

## Result against the pre-registered rule

**Held-out rule (E8's, via S-18): fail. "Clear drop (overfitting), do not adopt."** The user decides go/no-go for E12 (E-D5).

| Metric | Held-out (API) | dev10 (E4, CLI) | E4 spread | Drop | Diagnosis |
| --- | ---: | ---: | ---: | ---: | --- |
| evidence_recall | 0.821 | 0.908 | 0.044 | 0.087 | **Case mix**, not the model (finding 1) |
| comparison_agree | 0.833 | 1.000 | 0.0 | 0.167 | **S2 marks `test` when none is asked**, in 2 of 12 cases (finding 2) |
| judge_reasoning | 3.25 | 3.66 | 0.39 | 0.41 | Marginal (just over the spread); partly the same 2 cases |

**Everything else is clean:**
- 0 harness errors, 0 fallbacks, 0 refusals or escalations; every call ended `tool_use`.
- 11 accepted and 1 accepted_after_retry.
- pair_f1, amount_err and metric_agree at 1.0 / 0 on all 12. That includes the rare types: net_value case_27, analyzed test case_32, feasibility case_637, `>=` with a $0 cap case_29, video case_34, and 3 allocations at full spend case_26.
- Judge E/R/D: 4.67 / 3.25 / 4.50, with 9 pass and 3 weak.

## Per case

| Case | evidence_recall | comparison_agree | creative Δ | Label (S2) | Judge E/R/D |
| --- | ---: | ---: | ---: | --- | --- |
| case_04 | 0.880 | 1 | 0 | accepted | 5/4/5 pass |
| case_10 | 0.857 | 1 | 0 | accepted | 5/3/5 pass |
| case_18 | 0.905 | 1 | 0 | accepted | 5/4/5 pass |
| case_22 | 0.826 | **0** | 2 | accepted (S2 **salvaged**) | 3/3/4 weak |
| case_26 | 0.870 | 1 | 0 | accepted | 5/4/4 pass |
| case_27 | 0.905 | 1 | 0 | accepted | 5/2/5 pass |
| case_28 | 0.905 | 1 | 0 | accepted | 5/3/4 pass |
| case_29 | 1.000 | **0** | 1 | accepted | 4/3/4 weak |
| case_32 | 0.727 | 1 | 1 | accepted_after_retry | 5/3/5 weak |
| case_33 | 0.625 | 1 | 0 | accepted | 5/3/4 pass |
| case_34 | 0.750 | 1 | 0 | accepted | 4/3/4 pass |
| case_637 | 0.600 | 1 | 1 | accepted | 5/4/5 pass |

## Findings

1. **The evidence-recall drop is case mix.**
   - `code_evidence()` alone, with no model, reaches recall **0.815 on dev10 and 0.730 on holdout12**. Code's floor is 0.085 lower on held-out, set by which records the references cite; the observed drop is 0.087.
   - The model adds the same margin above that floor in both sets: +0.093 on dev10, +0.091 on held-out.
   - What it misses on held-out (31 citations) is all deliveries (20), scopes (6) and ads (5) that the references cite and neither code nor the model does. E3 showed that adding every delivery and scope costs too much precision (about 0.80 over the 37 samples).
   - No overfitting is visible here.

2. **S2 puts `test` in `asks` when the request asks for no test (case_22, case_29).**
   - Neither question asks for a test, and neither reference has a comparison or creative.
   - S2 returned `asks: ["fund", "test"]`. For case_22 this came after a failed re-ask: it was salvaged, with `test_result_needed_by` dropped.
   - S-11 then let the plan add a proposed test and creatives: comparison_agree 0, creative Δ 1–2, judge weak in both.
   - In E3, E4 and E7 on dev10, S2's `test` was correct every time, so this is new on held-out and the API.
   - At 2 of 12, it could touch a sizeable share of the 500.

3. **The judge needs a retry on 5 of 12 API calls** (17 calls for 12 verdicts): case_10, 18, 26, 28, 33.
   - Each time the model wrote reason text into the integer `reasoning` field and left out `reasoning_reason`, the same slip as E4's case_03 on the CLI.
   - S-14's fresh-call retry recovered every one, so no verdict was lost.
   - The field name `reasoning` invites it.

4. **One first-submit violation:** case_32 cited the brief's file name, `chagee.md`, as a `source_id`, and P7 rejected it; the retry fixed it.

5. **No other judge concerns stand out:**
   - case_32: the proposed follow-up's arms conflict with the kept ad.
   - case_29: also asks about a deduplication caveat.
   - case_27: Reasoning 2, though the verdict is pass.

## Cost (from `usage.jsonl`, priced with `run._cost`)

| Part | Calls | Cost (USD) | Per case |
| --- | ---: | ---: | ---: |
| Generation (S2 + S3) | 32 | 0.0479 | 0.0040 |
| Judge | 17 (5 retries) | 0.0348 | 0.0029 |
| **Total E10** | 49 | **0.0827** (estimate was about 0.12) | |

- Cache reads: 91,890 tokens for generation and 19,696 for the judge.
- **E12 projection:** generation about **$2.0** for 500 requests (harness: 1,333 calls, 11.8M input and 2.25M output tokens, $1.99).
- The judge slice (every repaired and fallback case plus 50 random) adds about $0.15–0.20 at this rate, less if finding 3 is fixed.
- **About $2.2 in total.**

## Recommended changes for the builder (before E12)

1. **Make S2's `test` ask carry a quote** that G2 checks against the question, like `test_prices` and `hard_stops`. Or require `test` to be dropped when no quote supports it, including on the salvage path.
   - Expected effect: case_22 and case_29 lose the spurious test and creatives. comparison_agree would be 1.0 on all 12 here, and judge Reasoning likely rises on those two.
   - Cheap check before E12: an API run of `case_22,case_29,case_01,case_30,case_636`, the two false positives plus three true test cases, at about $0.02. Confirm that the false `test` goes and the true ones stay.
2. **Judge schema:** give `JudgeVerdict`'s score fields descriptions ("integer 1–5"), or rename them `evidence_score` / `reasoning_score` / `decision_score`. This removes the retry on about 40% of judge calls in the E12 slice. Both arms of earlier judged runs used the same schema, so this changes nothing already compared.
3. **Optional:** a `plan.md` line saying to cite the brief by its campaign ID, not its file name (case_32).

**Go/no-go (the user's call):**
- **For go:** 0 harness errors and 0 fallbacks on the API; exact allocations and metrics on every held-out case, including all the rare types; the recall gap is explained by case mix.
- **Against going as is:** finding 2. Without recommendation 1, some share of the 500 rows may carry a proposed test and creatives nobody asked for.
- **My suggestion:** apply 1 (and 2), run the 5-case check, then E12.
