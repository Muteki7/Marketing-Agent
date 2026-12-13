# E9 results: API wiring and parity (💳, user-approved)

## Configuration

- Command: `python code/eval/run_eval.py --exp E9 --backend api --cases api3 --baseline code/eval/results/E4_20261213-1511 --confirm-api`
- Backend: **api** (key read from `.env` by the code); model `claude-haiku-5-5`; no variants
- Cases: api3 = case_01, case_12, case_16, × 1
- Code: tag `E7-media-not-adopted`, clean tree; 129 unit tests OK before the run
- Run: `code/runs/E9-20261213-1649-r1`
- Prompt hashes: per `config.json`. Same as E7: `interpret.md` and `plan.md` differ from E4, `judge.md` is unchanged (S-18).

## Result against the pre-registered rule (S-13)

**Pass, but the harness printed "fail: report the gap before going on" because of a rounding bug.**

| Condition | Result |
| --- | --- |
| `harness_errors` = 0 | yes |
| no fallback | yes: 2 accepted, 1 accepted_after_retry |
| each case's API `evidence_recall` within its E4 CLI range | yes, exactly (table below) |
| each case's API `comparison_agree` within its E4 CLI range | yes: 1.0 in all three, E4 range [1.0, 1.0] |

| Case | API evidence_recall | E4 CLI values (r1, r2, r3) | Inside? |
| --- | --- | --- | --- |
| case_01 | 12/13 = 0.923077 | 13/13, 13/13, 12/13 | yes (= min) |
| case_12 | 18/21 = 0.857143 | 19/21, 18/21, 19/21 | yes (= min) |
| case_16 | 20/23 = 0.869565 | 20/23, 20/23, 20/23 | yes (= the only value) |

**The bug** (`run_eval.rule_vs_baseline`, E9 branch):
- It compares `agg["per_case"][c][k]["mean"]`, which `across_repeats` rounds to 4 decimals (0.8571 and 0.8696), with E4's **unrounded** `min` and `max` (0.857142… and 0.869565…), allowing only 1e-9.
- So a value identical to E4's boundary reads as "outside": case_12 below the min, case_16 above the max.
- The exact fractions above are identical to values E4 produced.

## API behaviour

- **Errors and refusals:** none. No `refusal`, `escalate`, `harness_error`, `exception`, `fallback` or protocol event. Every call ended `stop_reason: tool_use`, so native tool-call plumbing works.
- **First-submit violation (1):** case_01's comparison arms were written as `arm_01 (ad_13 video control)` instead of `arm_01`, so P8 rejected the first submit and the retry fixed it.
  - This is the same slip as E4 finding 5, and it now reproduces on the API.
  - E4 recommendation 3 (bare arm IDs in `plan.md`) was never applied.
  - It cost case_01 two extra S3 turns, about 60% of that case's cost.
- **Cache reads on later calls: yes.**
  - The S3 system-and-tools prefix (5,411 tokens) is written once and read on later calls: case_12's S3 and case_01's S3 turns 2–3 each read 5,411.
  - The three cases start in parallel, so the first S2 and S3 calls each write the prefix instead of reading it: S2's 1,745 tokens are written 3 times, S3's 5,411 twice.
  - Totals: 16,233 cache-read, 16,057 cache-write and 47,657 uncached input tokens, plus 16,325 output tokens.
  - The case file and conversation history are uncached input. That is expected, since they differ per case.

## Actual cost (from `usage.jsonl`, priced with `run._cost` / `run.PRICES`)

| Case | Calls | Cost (USD) |
| --- | ---: | ---: |
| case_01 | 4 (S2 + 3 S3 turns) | 0.00795 |
| case_12 | 2 | 0.00307 |
| case_16 | 2 | 0.00408 |
| **Total** | 8 | **0.0151** |
| **Per case** | 2.7 | **0.0050** (estimate was ~0.008) |

- **For 500 cases:** roughly **$2.5** for generation at this rate, before the judge slice.
- **Caveats:** api3 is 3 cases, and case_01 shows a retry can nearly double a case's cost. E10's 12 cases give a better projection (S-18).
- **`cost_usd`:** `usage.jsonl` leaves it null on API lines; cost is computed from the token counts, as `usage_report.md` does.

## Recommended changes for the builder

1. **Fix E9's range check** so it compares unrounded values: score the case's raw value against `min`/`max`, or use a tolerance of 5e-5 to match the 4-decimal rounding. With that fix the run reads **pass** with no rerun needed: the inputs are unchanged.
2. **Optional, cheap:** apply E4 recommendation 3 (bare arm IDs in `plan.md` / the `arms` field description). It is the only first-submit violation seen on the API so far, and it affects analyzed A/B cases in the full run.
