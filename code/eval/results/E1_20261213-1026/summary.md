# E1 results

## Configuration

- Backend: None (offline, no model calls); model: n/a (snapshot default claude-haiku-5-5, unused)
- Cases: dev25 to choose (harness run), holdout12 to confirm, all 37 for the stop check
- Variants: {}
- Prompt hashes: {"prompts/interpret.md": "3be17f2944db", "prompts/plan.md": "caeff994fc68", "eval/prompts/judge.md": "cfb154ac9575"}
- Git: a92b213 (code dirty: False)
- Runs: none
- Commands:
  - `python code/eval/run_eval.py --exp E1 --cases dev25` (wrote this folder, `config.json`, `metrics.json`)
  - `python code/eval/offline/allocation_rules.py --cases holdout12 --json` → `holdout12.json`
  - `python code/eval/offline/allocation_rules.py --cases samples --json` → `samples37.json`
  - `python analysis_order_sensitivity.py <repo root>` → `order_sensitivity.json` (experimenter analysis)
  - `python analysis_rule_differences.py <repo root>` → `rule_differences.json` (experimenter analysis)

## Metrics

| Rule | dev25 pair_f1 | dev25 amount_err | dev25 exact | holdout12 pair_f1 | holdout12 amount_err | holdout12 exact | all 37 exact |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **R1[per_dollar]** | **1.0000** | **0.0000** | **25/25** | **1.0000** | **0.0000** | **12/12** | **37/37** |
| R1[absolute] | 1.0000 | 0.0250 | 24/25 | 1.0000 | 0.0000 | 12/12 | 36/37 |
| R2[per_dollar] | 0.9920 | 0.0090 | 24/25 | 0.9833 | 0.0257 | 11/12 | 35/37 |
| R3[x=0.1/0.25/0.5, per_dollar] | 0.9920 | 0.0090 | 24/25 | 0.9833 | 0.0257 | 11/12 | 35/37 |
| R2[absolute] | 0.9920 | 0.0340 | 23/25 | 0.9833 | 0.0257 | 11/12 | 34/37 |
| R3[x=0.1/0.25/0.5, absolute] | 0.9920 | 0.0340 | 23/25 | 0.9833 | 0.0257 | 11/12 | 34/37 |

`unalloc_err` is 0 for both R1 variants on every set; 0.009 (dev25) and 0.0257 (holdout12) for R2/R3.

### Where the rules differ (all 37; `rule_differences.json`)

| Case | Reference | Losing rule(s) | What they do instead |
| --- | --- | --- | --- |
| case_12 (net_value) | ad_53@scope_101 $75, ad_53@scope_46 $50 | every `absolute` rule | ad_53@scope_46 $89 first (net $343, 4.70/$), then ad_53@scope_101 $36 (net $329, 5.39/$) |
| case_16 | ad_69@scope_93 $30, ad_70@scope_121 $89, **ad_70@scope_93 $45** | R2, R3 (any X) | drop the second pair in scope_93, which takes the $45 left in the scope |
| case_26 | ad_120@scope_70 $25, ad_120@scope_113 $87, **ad_117@scope_70 $50** | R2, R3 (any X) | drop the second pair in scope_70 |

### How much the references constrain the order (`order_sensitivity.json`)

- **23 of 37 cases are order-sensitive:** at least one of 200 random orders (seed 13) of the proven pairs gives a different allocation. Filling in the **reversed** R1 order gets **all 23** wrong. R1 gets all 23 right.
- The other 14 cases give the same allocation in any order (one proven pair, or enough room for all of them).
- So ranking plus fill-to-room is well supported for `cost_per_outcome` (34 samples).
- **Weak spots:**
  - **net_value:** per dollar beats absolute on a **single** case (case_12). case_27 agrees under both.
  - **max_confirmed_outcomes:** case_03 is the only sample, and it has one proven pair, so ranking for this objective is **untested**. It affects 30 scored cases.
  - **Question-text and `reason` values:** E1 builds the case file without S2's question-text values (`stated_values`). For net_value cases whose value comes from the question text (probe8: case_36, case_44), a code allocation would need S2's output. No sample exercises that path.

### The rule as implemented (`code/eval/offline/allocation_rules.py`, R1)

1. **Candidates:** pairs that are `proven` (confirmed primary; confirmed secondary that meets the limit) and not `blocks`-ed (closed scope, $0 ad-limit, pending or unavailable metrics).
2. **Sort:**
   - `cost_per_outcome`: ascending.
   - `net_value`: net value ÷ past spend, descending.
   - `max_confirmed_outcomes`: count, descending.
   - Ties break on `scope_id`, then `ad_id`.
3. **Fill:** take each pair in that order and fund `min(budget left, ad-limit in force, scope room left)`.
   - Skip the pair if that amount is ≤ 0.
   - Skip the pair if its ad-limit is flagged `indivisible` and the amount is below that limit.
4. **Leftover:** `unallocated_budget_usd` = budget − Σ allocations. Room the proven pairs cannot use stays unallocated.

## Result against the pre-registered rule

**Best on dev25: R1[per_dollar]. Confirmed on holdout12: 12/12 exact. STOP condition met: R1[per_dollar] reproduces all 37 reference allocations exactly.**

- The per-dollar ranking for net_value, then fill-to-room, wins on the §4.3 order (pair_f1, then amount_err) on every set.
- Per eval_plan E1, this revisits D5: **the user decides** whether allocation moves into code. No change is made until then.
- This also settles the §0.5 open question between `plan.md` and `Schema.md` §5.6: rank net value **per dollar** (37/37), not by its absolute value (36/37). The evidence is one case.

## Recommended change for the builder

**Pending the user's decision on D5.** Options, in the order recommended:

**A. Code computes the allocation (recommended).**
- After S2 and G2, code runs R1 using S2's stated values and hard stops, and puts the result into the case file as the plan's allocations and `unallocated_budget_usd`.
- S3 writes the decision metrics, creative recommendations, comparisons, evidence and rationale around that allocation.
- G3 keeps P1–P8, plus a check that the allocation equals the code allocation.
- Changes D5 for allocations only.

**B. Code suggests, the model decides.**
- The case file carries the R1 allocation, labelled as the rule's result. `plan.md` tells the model to use it unless S2 found a reason not to, and to explain any deviation.
- D5 stays as it is. E3/E4 would measure how often the model deviates.

**C. Prompt only.**
- `plan.md` states R1 in words. P1–P8 enforce the limits only.

**Whatever the user chooses:**
1. In `prompts/plan.md`, rank net value **per dollar of past spend**, not by its absolute value.
2. Keep E5's case_54 (`max_confirmed_outcomes`) and the net_value probes (case_36, case_44, case_59, case_145) as the check on the untested parts of the rule.
3. Apply the change **before E3**, so E3/E4 measure the configuration that will ship.
