# E7 results: media descriptions vs metadata only

## Configuration

- Command: `python code/eval/run_eval.py --exp E7 --backend cli --cases dev10 --variant media=descriptions --judge --baseline code/eval/results/E4_20261213-1511`
- Backend: cli (subscription); model `claude-haiku-5-5`; variant `media_descriptions: true`
- Cases: dev10 **× 1** (10 case-runs plus 10 judge calls). **Documented deviation (S-18):** one repeat instead of two, compared against E4's 3-repeat means and spread.
- Code: tag `E7-ready` (7427a6c), clean tree; 129 unit tests OK before the run
- Run: `code/runs/E7-20261213-1628-r1`
- **Prompt hashes differ from E4** (S-18 keeps E4 as the baseline anyway):

| Prompt | E4 | E7 |
| --- | --- | --- |
| `prompts/interpret.md` | 3be17f2944db | 090ff7dd3bd7 (S-17) |
| `prompts/plan.md` | c620e6531806 | 35e5e8b01e18 (S-16, S-17, `fits_deadline` line) |
| `eval/prompts/judge.md` | cfb154ac9575 | cfb154ac9575 (unchanged) |

## Result against the pre-registered rule

**Do not adopt.**

- **The rule:** adopt only if judge Reasoning rises on case_01, case_30 and case_34 without a drop on the others.
- **case_34 isn't checked:** it is in holdout12, not dev10, so the rule as implemented checks only case_01 and case_30.
- **What failed:**
  - case_30 did not rise: 3.0 against E4's 3.0.
  - case_03 dropped: 2.0 against 3.5.

## Judge Reasoning per case vs E4

| Case | E7 E/R/D | E7 Reasoning | E4 Reasoning mean [min, max] | |
| --- | --- | ---: | --- | --- |
| case_01 (focus) | 5/4/4 pass | 4 | 3.67 [3, 4] | rises |
| case_30 (focus) | 5/3/4 weak | 3 | 3.00 [3, 3] | **no rise** |
| case_03 | 4/2/4 weak | 2 | 3.50 [3, 4] | **drop** |
| case_06 | 5/4/5 pass | 4 | 3.33 [3, 4] | |
| case_11 | 5/4/5 pass | 4 | 3.33 [2, 4] | |
| case_12 | 5/4/4 pass | 4 | 3.67 [3, 4] | |
| case_13 | 5/5/5 pass | 5 | 4.33 [4, 5] | |
| case_16 | 5/4/5 pass | 4 | 3.67 [3, 4] | |
| case_24 | 5/4/5 pass | 4 | 4.00 [4, 4] | |
| case_636 | 5/4/4 pass | 4 | 4.00 [4, 4] | |

**Aggregates vs E4** (mean, E4 spread):

| Metric | E7 | E4 mean | E4 spread | Beyond the spread? |
| --- | ---: | ---: | ---: | --- |
| judge_reasoning | 3.80 | 3.66 | 0.39 | no |
| evidence_recall | 0.941 | 0.908 | 0.044 | no |
| judge_evidence | 4.90 | 4.56 | 0.27 | yes, but not part of the rule |
| judge_decision | 4.50 | 4.42 | 0.36 | no |

Other numbers:
- 9 accepted and 1 accepted_after_retry (case_01, one first-submit violation)
- 0 harness errors, 0 parse failures
- 0 fallbacks
- pair_f1, amount_err and metric_agree at 1.0 / 0 by construction

**Why the two cases missed** (judge reasons, no extra analysis):
- **case_03:** the late-order tolerance is computed for the wrong ad's cohort (ad_06 instead of ad_08). This is the same computed-sub-question slip E4 recorded in its own repeats, and it is unrelated to media.
- **case_30:** the creative recommendation calls ad_135 "demo-first", but the vision timeline shows its first demo at 7.1 s and ad_137's at 0.0 s. The model had the media content and reversed the contrast.

## Recommended change for the builder

**None:**
- Keep `media=descriptions` off for generation, per the rule.
- Leave the cached descriptions in place for the judge, which sees them in both arms (S-4).
- With one repeat and judge noise of ±1 per case, the aggregate gains are inside E4's spread on every metric the rule cares about.
