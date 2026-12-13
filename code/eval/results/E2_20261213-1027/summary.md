# E2 results

## Configuration

- Backend: None (offline, no model calls); model: n/a (snapshot default claude-haiku-5-5, unused)
- Cases: all 37 reference plans
- Variants: {}
- Prompt hashes: {"prompts/interpret.md": "3be17f2944db", "prompts/plan.md": "caeff994fc68", "eval/prompts/judge.md": "cfb154ac9575"}
- Git: a92b213. The snapshot says `code dirty: True`, but `git status --porcelain code` shows only the untracked `code/eval/results/E1_20261213-1026/` and this folder. No source file changed.
- Runs: none
- Command: `python code/eval/run_eval.py --exp E2`

## Metrics

**G3 accepts (no P6 violation), per P6 tolerance:**

| Tolerance | 0.0 | 0.0001 | 0.001 | 0.002 | 0.005 | 0.006 | 0.01 | 0.02 | 0.05 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Plans accepted | 37 | 37 | 37 | 37 | 37 | 37 | 37 | 37 | 37 |

The comparison is `abs(plan - code) <= tol + 1e-9` (`policy._close`). At 0.0, the plan's value must equal the code value after 2-decimal rounding.

**Rounding rule: which 2-decimal rounding of the unrounded pooled value gives each reference value (476 values):**

| Rule | Matches |
| --- | ---: |
| Round half to even (`round(x, 2)`; also `Decimal` half-even on `repr`) | **476/476** |
| Round half up | 466/476 |
| Truncate | 339/476 |

The 10 half-up misses are all exact binary ties. Each time, the reference rounds to the even digit:

| Case | Pair | Field | Raw | Reference | Half-up |
| --- | --- | --- | ---: | ---: | ---: |
| case_02 | ad_02@scope_40 | primary | 5.125 | 5.12 | 5.13 |
| case_02 | ad_04@scope_54 | primary | 5.125 | 5.12 | 5.13 |
| case_07 | ad_29@scope_92 | primary | 9.125 | 9.12 | 9.13 |
| case_11 | ad_48@scope_96 | primary | 4.625 | 4.62 | 4.63 |
| case_13 | ad_56@scope_105 | primary | 8.125 | 8.12 | 8.13 |
| case_16 | ad_69@scope_93 | primary | 3.625 | 3.62 | 3.63 |
| case_22 | ad_99@scope_23 | secondary | 3.125 | 3.12 | 3.13 |
| case_29 | ad_131@scope_47 | primary | 7.625 | 7.62 | 7.63 |
| case_30 | ad_138@scope_27 | primary | 6.625 | 6.62 | 6.63 |
| case_30 | ad_135@scope_71 | primary | 3.625 | 3.62 | 3.63 |

## Result against the pre-registered rule

**Smallest tolerance at which G3 accepts 37/37: 0.0 (exact after rounding). Rounding rule: round half to even, to 2 decimals, applied once to the pooled ratio.**
- `cost_per_outcome` = Σspend / Σoutcomes.
- Rates = 100 · Σnumerator / Σdenominator.
- `db.r2` (`round(x + 0.0, 2)`) already does this.

## Recommended change for the builder

1. **`policy.py`:**
   - Set `P6_TOLERANCE = 0.0`, and keep the `+ 1e-9` float epsilon in `_close`.
   - Update the comment: it says "samples match at 0.006", but E2 found 0.0.
2. **Record the rounding rule:**
   - Add a note to `db.r2`.
   - Add a unit test that pins a tie, e.g. case_16 ad_69@scope_93 primary 3.625 → 3.62.
3. **`prompts/plan.md`:** tell the model to copy decision-metric values exactly as the case file gives them, not to recompute them. At tolerance 0, a value recomputed with half-up rounding (e.g. 3.63 instead of 3.62) is a P6 violation.
4. **Side effects to expect:**
   - `score_t1.metric_agree` imports `P6_TOLERANCE`, so it also becomes exact. That fits §4.1's "within P6 tolerance".
   - A model that recomputes values can raise `violations_first_submit` and move cases from `accepted` to `repaired`. Repair replaces P6 values with the code values, so the final rows are unaffected.
5. **Apply before E3,** so E3/E4 measure the gate that will ship.
