# E5 results: probe the untested rules

## Configuration

- Experiment E5 (eval_plan §6; command per §0.3, plus `--judge` because §3 says probe8 is checked with the invariants and the judge)
- Command: `python code/eval/run_eval.py --exp E5 --backend cli --cases probe8 --judge`
- Backend: cli (subscription, no API credits); model `claude-haiku-5-5`; no escalations
- Cases: probe8 × 1 = 8 case-runs plus 8 judge calls
- Variants: none
- Prompt hashes: `prompts/interpret.md` 3be17f2944db, `prompts/plan.md` c620e6531806, `eval/prompts/judge.md` cfb154ac9575 (same as E4)
- Code: branch `baseline`, git d69dd3f, **clean tree** (S-14 included)
- Run: `code/runs/E5-20261213-1548-r1`. Diagnostic rerun of case_36 alone: `code/runs/E5-20261213-1548-case36-rerun` (`python code/run.py --backend cli --cases case_36 --concurrency 1`)
- Checks before the run: 122 unit tests OK; `score_t1 --self-test` passed
- Offline scripts (no model calls), each with its saved output:
  - `repro_sqlite_race.py` → `repro_sqlite_race.txt`
  - `analysis_block_choice.py` → `analysis_block_choice.json`

## Result against the pre-registered rule

**Fail, caused by a harness bug.** The rule's own checks pass once that bug is out of the way.

| Check | Run r1 | case_36 alone |
| --- | --- | --- |
| `value_source_ok` case_59 | pass ¹ | |
| `value_source_ok` case_145 | pass | |
| `value_source_ok` case_36 | **fail**: harness error before S1 finished, fallback row | **pass** (accepted) |
| `value_source_ok` case_44 | pass | |
| case_219 pools only eligible deliveries | pass | |
| case_38 scope_329 bookable, cited to the brief | pass | |
| case_50 uses `ad-limit_10` | pass | |

¹ case_59 passed on a silently corrupted case file (finding 1).

The rule says "any failure is a build bug". The bug is finding 1, not the value-source path: case_36 passes when run alone. The pre-registered result stays **fail** until E5 is rerun after the fix.

S-7 also says E5's case_54 watches the per-dollar ranking for `max_confirmed_outcomes`. It is not a rule check, but **it fails: finding 2.**

## Metrics

| Metric | Value |
| --- | ---: |
| harness_errors | 0.25 (case_36 only; its one exception counts twice, as the exception and as a harness fallback) |
| violations_first_submit | 0.143 (1 of 7 non-fallback runs: case_54, finding 3) |
| cli_parse_failures | 0.0 |
| judge Evidence / Reasoning / Decision | 4.0 / 3.25 / 3.5 (8 verdicts; includes case_36's fallback row) |
| model calls / S3 turns / tool calls per case | 2.25 / 1.375 / 1.75 |
| seconds per case | 34.5 |

No reference plans exist for probe8, so there are no T1 reference metrics.

| Case | Label | Judge E/R/D | Note |
| --- | --- | --- | --- |
| case_59 | accepted | 5/4/4 pass | Planned on a case file with its `ads` list emptied by the race (finding 1) |
| case_145 | accepted | 4/5/4 pass | |
| case_36 | **fallback** (harness) | 2/1/2 fail | The judge graded the code-only fallback row; alone: accepted |
| case_44 | accepted | 4/3/5 pass | |
| case_54 | accepted_after_retry | 4/2/1 **fail** | The code allocation books the wrong block (finding 2); the forced test is bogus (finding 3) |
| case_219 | accepted | 5/4/5 pass | |
| case_38 | accepted | 4/4/4 pass | |
| case_50 | accepted | 4/3/3 weak | Proposed test marked `fits_deadline: true`, but its results land after the 2026-01-30 deadline |

Judge: 8/8 verdicts; no `judge_retry` was needed (S-14 untested here).

## Findings

### 1. Blocker: one SQLite connection shared by all worker threads. Builds crash or are silently wrong.

- **What happened:** case_36 failed at 0 s with `sqlite3.InterfaceError: bad parameter or other API misuse`, in `db.ads()` called from `build_case_file`. Run alone, it builds and plans fine.
- **Cause:**
  - `DB.__init__` opens one in-memory connection with `check_same_thread=False` ([db.py:167](../../../db.py)).
  - `default_db()` is an `lru_cache` singleton.
  - `run_batch` hands it to every pool thread with no lock: 3 threads on the CLI, **12 on the API**.
- **Reproduced offline** (`repro_sqlite_race.py`: probe8 built 20 times over, compared with single-thread builds):

| Threads | Connection | Identical | Silently different | Raised |
| ---: | --- | ---: | ---: | ---: |
| 3 | shared (as now) | 137 / 160 | **10** | 13 |
| 12 | shared (API setting) | 100 / 160 | **34** | 26 |
| 3 | one per thread | 160 / 160 | 0 | 0 |
| 12 | one per thread | 160 / 160 | 0 | 0 |

- **Exceptions seen:** `InterfaceError`, `IndexError`, `KeyError: 'scope_…'`, pydantic `ValidationError`s with `None` fields, `TypeError`.
- **The silent case is the dangerous one:**
  - **In this run, case_59's case file had its `ads` list empty** (7,174 characters against 8,424 rebuilt), so the model planned without ad copy or media.
  - Its allocation and metrics happened to be unaffected, and it passed both the rule check and the judge.
  - The race could just as well corrupt candidates, reports or scopes. G3 would then check the plan against the same wrong case file.
  - Scoring and judging rebuild the case file on one thread, so the corruption would not show up in T1 either.
- **Earlier runs:** every case file in E3 (10) and E4 (30) matches a single-thread rebuild on candidate, scope and comparison counts and JSON length, so those runs look unaffected. That check can't rule out same-length corruption.
- **For E12:** at `api_concurrency` 12 about one build in five would raise or be silently wrong.

### 2. R1's greedy per-dollar fill books the wrong indivisible block (case_54 and 9 more scored cases).

- **case_54:** the request asks for one signed block that "supports more retained orders", and gives the method: block budget ÷ historical spend × outcomes, rounded down.
  - ad_41's $150 block projects ⌊150 / 1,453.08 × 108⌋ = **11**.
  - ad_42's $71 block projects ⌊71 / 1,453.08 × 156⌋ = **7**.
  - `allocate()` ranks ad_42 first on value per dollar (0.107 against 0.074) and books $71. ad_41's $150 block then can't fit in the $89 left, so it's skipped.
  - The judge's Decision score of 1 is right. The model's own rationale computed 11 against 7 and asked the reviewer to confirm the ranking.
- **Scale** (`analysis_block_choice.py`): R1's fill rule replayed over every order of the ranked pairs, keeping the order with the largest projected total (Σ amount × value per dollar).
  - **10 of the 500 scored cases** come out better than R1: case_54, 63, 197, 247, 307, 308, 440, 477, 520, 586.
  - All ten are `max_confirmed_outcomes` (a third of the 30 such cases), all have exactly two indivisible blocks and "one booking / one block" wording, and in each R1 books the cheaper block.
  - No `cost_per_outcome` or `net_value` case is affected.
  - **The best-total choice still reproduces all 37 reference allocations**, so the fix costs nothing on the labelled data.
  - In no case does the best-total choice fund two blocks under one-booking wording.
- **Why it slipped through:** this is the untested part of S-7. Per-dollar ranking for `max_confirmed_outcomes` was the user's choice, and the one labelled sample, case_03, has no indivisible blocks.

### 3. Signed booking prices read as test prices, so G3 forces an invented test (case_54).

- S2 recorded both block prices as `test_prices`, though its own item text says "(not a per-arm test fee)" and `asks` was only `["fund"]`.
- P8 then rejected the first submit: "no proposed test … the request gives test prices" ([policy.py:389-390](../../../policy.py)).
- The model complied by inventing a $221 "head-to-head" of both blocks, with `fits_budget: false`.
- The request asks for no test, so the forced entry adds a wrong comparison to the row. In the samples, comparisons appear only when a test is asked for or analyzed.

### 4. Minor

- **case_50:** the proposed test is marked `fits_deadline: true` while its rationale says results land after the deadline. G3 checks `fits_deadline` only when S2 records `test_result_needed_by`.
- **Harness:** `harness_errors` counts case_36's single exception twice, as the exception and as the fallback (0.25 for one bad case of 8). Not a problem for any rule, since all require 0.

## Recommended changes for the builder

1. **Fix the connection sharing before any further concurrent run, and above all before E12.**
   - Give each thread its own `DB`: a `threading.local()` in `default_db()`, or construct a `DB` per worker in `run_batch`. One per thread gave 0 errors in 320 builds.
   - A lock around every query would also work, but every `self.con` use would have to go through it.
   - Add a unit test: the race script's shared-vs-per-thread check, asserting identical builds over 3 and 12 threads.
   - Then **rerun E5**: 8 case-runs. Case_59 was planned on a corrupted case file, and case_36 needs to pass in the batch.
2. **Choose indivisible blocks by best projected total, not greedily (user decision: it revisits S-7).**
   - When ranked pairs include indivisible blocks, `allocate()` searches the feasible combinations under budget, scope room and ad-limits (at most 7 ranked pairs in any scored case, so exhaustive search is cheap) and keeps the one with the largest Σ amount × value per dollar.
   - Divisible pairs keep R1's per-dollar fill.
   - Offline: matches all 37 references and changes exactly the 10 cases above.
   - Re-check P9's rationale text ("rank … by value per dollar") and the `allocation_brief` wording so the model explains the new choice.
3. **Don't let booking prices trigger P8's required test.**
   - Require a proposed test from prices only when S2's `asks` includes `test` (`prices_given = bool(interp.test_prices) and "test" in interp.asks`).
   - And/or tell `interpret.md` that a signed booking or block price ("full block price, not a per-arm test fee") is not a test price.
   - Check that the 37 samples and E4's three test cases still pass.
4. **Optional:** count a harness fallback caused by an exception once, not twice.

**Next:**
- Apply 1, then rerun E5.
- 2 and 3 need the user's decision on 2; both are offline-checkable against the 37 samples.
- After that, E6, E7 and E8. Whether E4 needs a rerun: E3 and E4 case files look unaffected by the race (finding 1), so the E4 baseline stands. But change 2 alters no dev10 allocation (R1 and best-total both match all 37 references), and change 3 alters no E3/E4 case: in all 40 of those interpretations, test prices appear only in case_636, always with `test` in `asks`. So E4 stays a valid baseline either way.
