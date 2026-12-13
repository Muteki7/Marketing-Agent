# E3 results

## Configuration

- Backend: cli; model: claude-haiku-5-5 (escalation model claude-sonnet-5-5, not triggered)
- Cases: dev10 x 1 repeats (10 case-runs; CLI batch cap 15)
- Variants: {} (few_shot 0, media descriptions off, effort default, max_turns 8)
- Prompt hashes: {"prompts/interpret.md": "3be17f2944db", "prompts/plan.md": "a06dbb56fa66", "eval/prompts/judge.md": "cfb154ac9575"}
- Git: 037f099 (code dirty: False). Built with S-7 (code allocation, P9), S-8 (P6 tolerance 0.0) and S-9 (code-only fallback rows).
- Runs: E3-20261213-1342-r1 (traces, usage and policy under `code/runs/E3-20261213-1342-r1/`)
- Command: `python code/eval/run_eval.py --exp E3 --backend cli --cases dev10`
- Experimenter analysis: `analysis_e3.py` → `analysis_e3.json` (no model calls)
- Volume: 28 model calls (11 S2, including case_12's retry, and 17 S3), about 57 s per case, 3 processes at once. No usage-limit message.

## Metrics (mean over repeats; range across repeat means)

| Metric | Mean | Min | Max | Spread |
| --- | ---: | ---: | ---: | ---: |
| pair_f1 | 1.0 | 1.0 | 1.0 | 0.0 |
| amount_err | 0.0 | 0.0 | 0.0 | 0.0 |
| unalloc_err | 0.0 | 0.0 | 0.0 | 0.0 |
| metric_agree | 1.0 | 1.0 | 1.0 | 0.0 |
| evidence_recall | 0.5635 | 0.5635 | 0.5635 | 0.0 |
| evidence_precision | 0.8156 | | | |
| comparison_agree | 1.0 | 1.0 | 1.0 | 0.0 |
| creative_count_delta | 2.0 | | | |
| violations_first_submit | 0.0 | 0.0 | 0.0 | 0.0 |
| harness_errors | 0.0 | 0.0 | 0.0 | 0.0 |
| cli_parse_failures | 0.1 | 0.1 | 0.1 | 0.0 |
| model_calls | 2.8 | 2.8 | 2.8 | 0.0 |
| s3_turns | 1.7 | 1.7 | 1.7 | 0.0 |
| tool_calls | 2.8 | 2.8 | 2.8 | 0.0 |
| seconds | 56.71 | 56.71 | 56.71 | 0.0 |

## Per case

| Case | pair_f1 | amount_err | metric_agree | evidence_recall | evidence_precision | creative (gen/ref) | S2 | S3 turns | label |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- |
| case_01 | 1.000 | 0.000 | 1.000 | 0.769 | 0.667 | 3/1 | accepted | 2 | accepted |
| case_03 | 1.000 | 0.000 | 1.000 | 0.360 | 0.900 | 2/0 | accepted | 2 | accepted |
| case_06 | 1.000 | 0.000 | 1.000 | 0.524 | 0.786 | 2/0 | accepted | 2 | accepted |
| case_11 | 1.000 | 0.000 | 1.000 | 0.409 | 0.750 | 0/0 | accepted | 2 | accepted |
| case_12 | 1.000 | 0.000 | 1.000 | 0.714 | 1.000 | 2/0 | accepted_after_retry | 1 | accepted |
| case_13 | 1.000 | 0.000 | 1.000 | 0.571 | 0.750 | 0/0 | accepted | 1 | accepted |
| case_16 | 1.000 | 0.000 | 1.000 | 0.609 | 0.933 | 5/0 | accepted | 1 | accepted |
| case_24 | 1.000 | 0.000 | 1.000 | 0.500 | 0.917 | 3/0 | accepted | 3 | accepted |
| case_30 | 1.000 | 0.000 | 1.000 | 0.478 | 0.579 | 4/1 | accepted | 2 | accepted |
| case_636 | 1.000 | 0.000 | 1.000 | 0.700 | 0.875 | 2/1 | accepted | 1 | accepted |

**Outcome labels:**
- 10/10 `accepted`, every one on the first `submit_plan`.
- No `repaired` or `fallback` cases, no escalations, no refusals. `policy.jsonl` shows no violations and no repairs.

**Harness errors:**
- None: no `exception` or `harness_error` trace events.
- `output.csv`: 10 rows, the exact header, LF only, and every `_json` cell is a compact single-line array.

## Result against the pre-registered rule

**pass**

- `harness_errors` = 0.
- Every case writes a valid row (10/10).
- No fallback caused by the harness (0).
- CLI protocol parse failures: 0.1 per case, against the limit of ≤ 1. This counts case_24 only (see finding 3).
  - With case_12's S2 slip counted as well, it is 0.2 per case. Still a pass.
- Information only: labels {"accepted": 10}; pair_f1 1.0.
  - pair_f1, amount_err and metric_agree are 1.0 because code computes the allocation (S-7) and the model copies the metric values (S-8).
  - They no longer measure the model on the labelled sets. From here on, the model's own quality shows in evidence, creative recommendations, comparisons and T2.
- **STOP: the user confirms the session limit held before any 30-run batch** (and raises `CLI_BATCH_CAP` to 30 for E4).

## Findings (directional: CLI, one repeat; E-D5)

**1. Evidence recall is the weak metric (0.56). The misses are systematic.**
- Of the 91 reference citations the plans missed, 75 are outcome or secondary reports and 12 are deliveries.
- The references cite the reports of **every candidate pair**, funded or not. The model cites mostly the funded pairs.
- `policy.code_evidence()` already lists the request, every candidate's reports and the cap behind each amount (S-9 uses it for fallback rows).
- Merging it into each accepted plan, offline on the E3 plans:

| Citations | dev10 recall | dev10 precision |
| --- | ---: | ---: |
| Model only (E3) | 0.5635 | 0.8156 |
| `code_evidence()` only | 0.8151 | 0.9909 |
| **Model ∪ `code_evidence()`** | **0.9207** | **0.8731** |

- On all 37 samples, `code_evidence()` alone reaches recall 0.7986 at precision 0.9975.
- Adding every candidate's delivery IDs (and scopes) raises recall to 0.90–0.94 but drops precision to about 0.80. The references cite only some deliveries, so this is **not** recommended. Delivery and scope citations stay with the model.

**2. Too many creative recommendations: 23 generated against 3 in the references.**
- Across all 37 samples, a reference has creative recommendations **exactly when** it has comparisons: 7 cases with both, 30 with neither.
- In E3, S2's `asks` included `test` in exactly the 3 cases whose references have creative recommendations (case_01, case_30, case_636).
- The other 7 cases produced 14 unrequested recommendations.
- Their content is T2's job. The count is a §4.1 metric.

**3. Two CLI protocol slips, both recovered within the turn limit.**
- **case_24, S3 turn 1:** a long (~7 KB) `submit_plan` reply was malformed JSON ("Expecting ',' delimiter", char 7237), even with `--json-schema` on.
  - The protocol nudge recovered it.
  - Counted in `cli_parse_failures`. See `traces/case_24.jsonl`, event `nudge`, kind `protocol`.
- **case_12, S2 turn 1:** the model wrapped its reply as a call to a tool named `StructuredOutput`, with the real `{"tool_calls": [...]}` nested in its args.
  - The backend passed that through as a call to an unknown tool, so S2 needed a retry (`accepted_after_retry`).
  - **Not** counted in `cli_parse_failures`, because it shows up as an S2 retry rather than a protocol nudge. See `traces/case_12.jsonl`, S2 assistant turn 1.

**4. Minor doc inconsistency.** `eval_plan.md` §0.5 still says "The P6 tolerance defaults to 0.01". `policy.P6_TOLERANCE` is 0.0, per S-8.

## Recommended change for the builder

1. **Merge the code citations into accepted plans** (finding 1).
   - In `complete_plan()`, take the union of the model's `evidence_refs` and `code_evidence(ctx, alloc)`, deduplicated by `source_id`. Where both cite the same ID, keep the model's `detail`.
   - This follows D1: code adds the citations it can state, and the model adds the rest (ab-test, video-segment, ad, media, delivery).
   - Check that all 37 reference plans and every E3 plan still pass P7 after the merge.
2. **Write creative recommendations and comparisons only when they are asked for** (finding 2).
   - In `prompts/plan.md`, say to write `creative_recommendations` only when the interpretation's `asks` includes `test`, `creative_edit` or `new_creative`, or when a creative detail changes the funding decision. Otherwise leave it `[]`.
   - Alternatively, have code clear the field when `asks` is `["fund"]`. That is stricter, but it would hide a legitimate case where creative evidence changes the decision. The prompt change is the safer first step.
3. **`CliBackend`: unwrap a `StructuredOutput` pseudo-call** whose args hold a `tool_calls` list, and treat it as that list (finding 3, case_12).
   - Add a unit test for the shape seen in `traces/case_12.jsonl`.
   - If unwrapping is not wanted, count it as a protocol failure so `cli_parse_failures` reports it.
4. **Fix `eval_plan.md` §0.5:** the P6 tolerance is now 0.0 (finding 4).
5. **Ordering:**
   - Changes 1–2 touch output quality and the prompt. If applied, apply them **before E4**, so the E4 baseline and its spread describe the configuration that will ship.
   - Changes 3–4 are harness and documentation fixes and don't affect the baseline.
