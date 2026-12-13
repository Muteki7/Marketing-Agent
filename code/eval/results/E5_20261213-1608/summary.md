# E5 rerun results: probe the untested rules (after S-15 to S-17)

## Configuration

- Experiment E5, rerun after the first E5 (`../E5_20261213-1548`, failed on a harness bug) per eval_plan §0.3
- Command: `python code/eval/run_eval.py --exp E5 --backend cli --cases probe8 --judge`
- Backend: cli (subscription, no API credits); model `claude-haiku-5-5`; no escalations
- Cases: probe8 × 1 = 8 case-runs plus 8 judge calls
- Variants: none
- Code: tag **`E5-fixes`** (176a825, branch `baseline`), clean tree. Includes:
  - S-15: one DB connection per thread
  - S-16: best projected total for indivisible blocks
  - S-17: test prices force a test only when one is asked
- Prompt hashes:
  - `prompts/interpret.md` **090ff7dd3bd7**
  - `prompts/plan.md` **4117eff5432b**
  - `eval/prompts/judge.md` cfb154ac9575
  - Both generation prompts differ from E4 and the first E5 (3be17f2944db / c620e6531806); the judge prompt is unchanged.
- Run: `code/runs/E5-20261213-1608-r1`
- Checks before the run: 129 unit tests OK; `score_t1 --self-test` passed
- Offline scripts (no model calls), each with its saved output:
  - `repro_sqlite_race_after_fix.py` → `.txt`
  - `analysis_e5_rerun.py` → `analysis_e5_rerun.json` (run with `PYTHONIOENCODING=utf-8`)

## Result against the pre-registered rule

**Pass.** Every check passes in the batch.

| Check | First E5 (1548) | Rerun (1608) |
| --- | --- | --- |
| `value_source_ok` case_59 | pass, on a corrupted case file | **pass** |
| `value_source_ok` case_145 | pass | **pass** |
| `value_source_ok` case_36 | fail (harness error) | **pass** |
| `value_source_ok` case_44 | pass | **pass** |
| case_219 pools only eligible deliveries | pass | **pass** |
| case_38 scope_329 bookable, cited to the brief | pass | **pass** |
| case_50 uses `ad-limit_10` | pass | **pass** |

All 8 runs are `accepted` on the first submit: 0 first-submit violations, 0 harness errors, 0 fallbacks, no repairs.

## Metrics

| Metric | First E5 | Rerun |
| --- | ---: | ---: |
| harness_errors | 0.25 | **0.0** |
| violations_first_submit | 0.143 | **0.0** |
| cli_parse_failures | 0.0 | 0.125 (case_44 S3 malformed JSON; recovered) |
| judge Evidence / Reasoning / Decision | 4.0 / 3.25 / 3.5 | **4.63 / 3.63 / 4.38** |
| judge verdicts | 5 pass, 1 weak, 2 fail | 5 pass, 3 weak, 0 fail |
| model calls / S3 turns / tool calls per case | 2.25 / 1.375 / 1.75 | 2.125 / 1.125 / 1.0 |
| seconds per case | 34.5 | 34.9 |

There are no reference plans for probe8, so no T1 reference metrics. Protocol events, all recovered:
- 1 S3 parse error (case_44)
- 3 `StructuredOutput` unwraps: case_59 S2 and S3, case_219 judge
- no `judge_retry` was needed

| Case | Label | Judge E/R/D | Note |
| --- | --- | --- | --- |
| case_59 | accepted | 4/3/3 weak | Fallback ad_102 shares ad_101's unverified creative requirement |
| case_145 | accepted | 4/3/4 weak | Funded ad's creative requirement unverified, no fallback named; judge also queries the confirmed net-value rows vs the projections |
| case_36 | accepted | 5/4/5 pass | |
| case_44 | accepted | 5/4/5 pass | |
| case_54 | accepted | 5/4/5 pass | Books ad_41 $150 (finding 2) |
| case_219 | accepted | 5/4/5 pass | |
| case_38 | accepted | 5/4/5 pass | |
| case_50 | accepted | 4/3/3 weak | Test readout on Jan 31 vs decision deadline Jan 30 (finding 3) |

## Findings

### 1. S-15 fixed the race: case_36 and case_59 build correctly in the batch

- **In the batch:** every case file matches a fresh single-thread build. The full case-file JSON in each S3 prompt is identical to it, for all 8 cases, after applying S2's stated values as `run.py` does. That step matters for case_59, case_36 and case_44.
  - case_59's case file is 8,424 characters; the first E5 recorded 7,174, with `ads` empty.
  - case_36 built and was accepted.
- **Offline** (`repro_sqlite_race_after_fix.py`, probe8 × 20 builds per setting, compared with single-thread builds):

| Mode | 3 threads | 12 threads |
| --- | --- | --- |
| A. production: each worker calls `default_db()` (thread-local) | 160/160 identical | 160/160 identical |
| B. the old bug: main thread's DB passed to workers | 160/160 raise `ProgrammingError` (same-thread check), **0 silent** | 160/160 raise, **0 silent** |
| C. explicit `DB()` per thread | 160/160 identical | 160/160 identical |

- **Result:** 0 mismatches. Any reintroduced cross-thread sharing now fails loudly instead of corrupting case files.

### 2. S-16 and S-17 fixed case_54: ad_41's $150 block, no forced test

- **Code allocation and plan:** ad_41@scope_336 **$150**, with $10 unallocated. The rationale gives ⌊150 / 1,453.08 × 108⌋ = 11 against ⌊71 / 1,453.08 × 156⌋ = 7 for ad_42.
- **No forced test:**
  - S2 recorded **no `test_prices`** (asks `["fund"]`; its notes call them "signed block prices"), so P8 did not demand a test.
  - The plan has **no comparisons** and no creative recommendations, and says "no test is proposed because the request asks only for funding".
- **Judge:** 5/4/5 pass (was 4/2/1 fail).

### 3. case_50's `fits_deadline`: the judge still flags it, but the model follows the request and `plan.md`

- **The request:** "decide whether both arms can report **by January 31**". The decision deadline is 2026-01-30.
- **What the run did:**
  - S2 recorded `test_result_needed_by` 2026-01-31, quoting "can report by January 31".
  - The plan computes the readout as January 31 and sets `fits_deadline: true`.
- **The judge** (4/3/3 weak, as in the first E5) measures the test against the decision deadline, so it says the test "cannot inform the decision in time".
- **Who is right:** `plan.md` defines `fits_deadline` against the request's "date for the result", which here is January 31. So the model follows the spec, and the judge applies a different date.
- **No reference to settle it:** all 7 labelled samples with a proposed test leave `fits_deadline` null, and none names a result date in its question.
- **Verdict:** the issue persists in the judge's score, but it is a spec-versus-rubric mismatch, not a model error. This corrects the first E5 summary, which listed it as a model error (its finding 4).

### 4. Remaining judge "weak" notes concern unverified creative requirements (case_59, case_145)

- Both funded ads carry an ad-limit with a creative requirement that the plan flags as unverified.
- In case_59 the stated fallback shares the same requirement.
- This is the exception class the planned constraints variant (§0.7) targets: an ad-limit whose text sets a creative requirement the ad may not meet. The variant can watch these two cases.
- Nothing to change in the current code.

## Recommended changes for the builder

1. **Decide what `fits_deadline` means when the request's result date is after the decision deadline** (finding 3). Either:
   - keep `fits_deadline` against the request's result date (as now) and add one line to `plan.md`: "if the result date falls after `decision_deadline`, say so in the rationale". Then add the same reading to `eval/prompts/judge.md`. Changing `judge.md` breaks byte-identity with the E4 judge (§5), so do it only alongside a new judged baseline, or
   - define it against the earlier of the two dates.

   It affects only cases whose question names a result date. The first option is cheaper and keeps the E4 baseline intact if only `plan.md` changes. Note that a `plan.md` change also alters the generation prompt, so later variants would compare against a slightly different prompt.
2. **None needed for E5 itself.** S-15 to S-17 work as intended.

**Next:** E6, E7 and E8 against the E4 baseline (`code/eval/results/E4_20261213-1511`), per §0.3.

**Caveat for the user:** S-16 and S-17 change no dev10 *allocation* or test-price outcome, but they did change both generation prompts (`interpret.md`, `plan.md`). E6–E8 on the current code would therefore differ from E4 in their prompt text as well as in the variant under test. There are two ways to handle it:
- **Accept E4 as is.** The edits are narrow: block prices are not test prices, plus a block-choice note. This is cheap.
- **Re-record the baseline** on `E5-fixes`: 30 case-runs plus 30 judge calls, so every later comparison is like-for-like.

The user decides.
