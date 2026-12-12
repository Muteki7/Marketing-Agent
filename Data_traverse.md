# The goal of this markdown is to list finding about our datasets and list out the connections we are able to find.

> Scope of this pass: `AGENTS.md`, `problem_statement.md`, `dataset/output_json.md`, `dataset/sample_marketing_requests.csv` (all 37 rows), `dataset/sample_output.csv` (12 cases read in full, the rest summarised by script), one brief (`campaign_briefs/starbucks.md`), and summary statistics of `dataset/marketing_requests.csv`. **No `.sqlite` file was opened.** Anything about the sqlite contents below comes from `problem_statement.md` or is inferred from the IDs used in the sample outputs.

---

## 1. Input: `marketing_requests.csv` / `sample_marketing_requests.csv`

| Column | Notes |
| --- | --- |
| `case_id` | `case_01`…`case_35`, `case_636`, `case_637` in the sample. Key into `case_scopes.sqlite`. |
| `campaign_id` | `campaign_01`…`campaign_30`. Several cases share a campaign (e.g. `campaign_03` → case_01, 04, 34). The brief file is named by brand (`starbucks.md`), and the brief contains `campaign_03`, so we need a campaign_id → brief-file lookup. |
| `question` | Free text. **This is where the trap is**: it names the cities, the misleading metric, what-if calculations, and extra prices (e.g. $25 per test arm). |
| `as_of` | Evidence cutoff. Only reports published by this date count. |
| `decision_deadline` | 1–4 days after `as_of`. Used to decide whether a *pending* report could arrive in time (“revisit” vs. “too late”). |
| `budget_usd` | The money to split (sample: 0–200; scored: 120–215, no zero-budget rows). |
| `objective` | `cost_per_outcome` (418/500), `net_value` (52/500), `max_confirmed_outcomes` (30/500). |
| `success_event` | The exact qualifying outcome (e.g. `first_fulfilled_attributed_app_order`). Must match the outcome report's measurement definition. |
| `outcome_value_usd` | Set for `net_value` (36 of 500 rows). **16 `net_value` rows have no value here**, so the value may be stated in the question text or the brief. |
| `incentive_cost_usd` | Set for 10 of 500 scored rows (none in the sample). Probably subtracted per outcome in net value. |
| `secondary_metric`, `secondary_operator`, `secondary_limit_pct` | Guardrail. Operator is `<=` for 490 rows and `>=` for 10 (a floor, e.g. delivery success ≥ 92%). |

Scored set: 500 rows, 30 campaigns, `as_of` between 2026-01-13 and 2026-12-20.

---

## 2. Output: `sample_output.csv` structure (confirmed against `output_json.md`)

Columns: `case_id, allocations_json, unallocated_budget_usd, decision_metrics_json, creative_recommendations_json, comparisons_json, evidence_refs_json, rationale`.

**Checked by script:** for all 37 sample rows, `sum(allocation_usd) + unallocated_budget_usd == budget_usd` holds exactly. Allocations are whole dollars.

### Keys actually used in the samples (superset of the guide)
- **allocations_json**: `ad_variant_id`, `scope.scope_id`, `allocation_usd`. 0–3 entries. The same ad can appear in two scopes (case_12: `ad_53` in two scopes; case_16: `ad_70` in two scopes).
- **decision_metrics_json**: `ad_variant_id`, `scope`, `spend_usd`, `qualifying_outcomes`, `primary{name,value,unit,status}`, `secondary{name,value,unit,status,operator,limit,meets_limit}`. Later samples (636/637) also add `numerator`/`denominator` to `secondary`. Lists **every candidate ad × scope pair**, failures and pending ones included, not only the funded ones (case_02 lists 10, case_03 lists 10).
- **creative_recommendations_json**: `ad_variant_id`, `element`, `proposed_change`, `reference` (timestamp, image detail or exact copy line), plus extra `reason` and `source_id`.
- **comparisons_json**: `status` (`analyzed`/`proposed`), `comparison_id`, `arms`, `varied`, `held_fixed`, then `finding` (analyzed) or `decision_rule` (proposed). Test costing adds `estimated_cost_usd`, `available_for_test_usd`, `fits_budget`.
- **evidence_refs_json**: `source_id` + `detail`. Count of source prefixes across all 37 samples: `secondary-report` 270, `outcome-report` 269, `delivery` 78, `scope` 67, `case` 37, `ad` 15, `ad-limit` 10, `video-segment` 4, `ab-test` 2.

### Formulas inferred from the numbers
- `cost_per_outcome = spend_usd / qualifying_outcomes`, rounded to 2 dp (case_02 `ad_01`: 62 / 13 = 4.77).
- `secondary rate = numerator / denominator × 100`, 2 dp (case_02: 1/14 = 7.14%; case_636: 2/24 = 8.33%).
- `net_value = qualifying_outcomes × outcome_value_usd − spend_usd` (case_12 `ad_51`: 19 × 26 − 58 = 436). Ranking is by **net value per dollar of spend**, not by total (case_12 rationale: “$5.39 versus $4.70”).
- `max_confirmed_outcomes`: primary value = outcome count, `unit: "count"` (case_03).
- Status: `confirmed` if published ≤ `as_of`; `pending` (value `null`, `meets_limit: null`) if expected later. **A measured zero is `0.0` and passes; a blank or pending report is `null` and cannot pass** (case_24).

### Inferred allocation algorithm
1. Keep only **eligible** client scopes for this case. A scope cap of $0 means closed (case_03 Twin Cities, case_34 Seattle).
2. In each scope, keep ads whose secondary is **confirmed and meets the limit**. Pending or failing ads are excluded even if they are cheaper.
3. Rank by the primary objective and fill in that order.
4. Each allocation = min(remaining budget, remaining scope cap, ad-specific `ad-limit` cap). An ad-limit uses up part of the scope cap: case_16 London has a $75 cap, `ad_69` is limited to $30, and `ad_70` gets the remaining $45.
5. Whatever no cap can take goes to `unallocated_budget_usd`. It can be the full budget (case_13: $200, nothing qualifies).
6. Test costs are **not** taken from allocations. They are compared with the remaining (unallocated) budget (case_636: $60 left ≥ $50 → fits; case_637: $30 < $50 → doesn't fit).

---

## 3. Examples read in detail

| Case | Brand / campaign | What it tests | Key takeaways |
| --- | --- | --- | --- |
| **case_01** | Starbucks / campaign_03 | Completed A/B + proposed test + video timestamp | Boston video is cheaper ($6) but uninstalls are 12% > 10%, so Boston text (`ad_12`) is funded, capped at **$55 by `ad-limit_01`**. Seattle video (`ad_13`, scope_29) gets $110 (scope cap). $15 unallocated. Seattle text's uninstall report arrives Jun 8, after the Jun 7 deadline, so it can't change today's plan. Creative rec cites `video-segment_02` at 00:03–00:04. Uses `ab-test_01` arms `arm_01`/`arm_02`. |
| **case_02** | IKEA / campaign_01 | Eligibility trap: same city, wrong audience | The “30 Chicago requests” came from an **ineligible audience delivery**. Matching on city name gives the wrong answer; scope_id/eligibility does not. Funds `ad_05`@scope_54 (NYC) and `ad_04`@scope_40 (Chicago), $77 each (scope caps). $17 left. Lists 10 ad×scope metric rows. |
| **case_03** | Target / campaign_02 | `max_confirmed_outcomes`, closed market | Twin Cities scope cap $0 (buy ended). The volume leader `ad_08` fails on late orders. `ad_06` in Chicago passes and gets $73. $112 unallocated. |
| **case_07** | AT&T / campaign_06 | Outcome definition trap | Phone-line activity ≠ household outcome. The outcome report has to be the **household** definition. Combined: 26 households, 2 failures in 28 reviews. |
| **case_12** | Barnes & Noble / campaign_11 | `net_value` | Uses `outcome_value_usd = 26`. Ranks by net value per $ of spend. Same ad in two scopes. Full $125 used. |
| **case_13** | Ramp / campaign_12 | Nothing qualifies | All settled Northeast ads fail the no-show limit, and West Coast reports land Jan 23, after the Jan 22 deadline. `allocations = []`, $200 unallocated. Names a pending candidate to revisit (`ad_56`, report due Jan 20). |
| **case_16** | Red Bull / campaign_15 | Layered caps and ordering | `ad-limit_05` ($30) for `ad_69` in London, then `ad_70` West Midlands $89 (scope cap), then `ad_70` London $45 (75 − 30). $36 left. |
| **case_24** | Stripe / campaign_23 | Zero vs blank | `ad_107` has 0 misroutes in 30 reviews: value `0.0`, passes. `ad_112` has no published count: `null`, `pending`, can't be approved. |
| **case_32** | CHAGEE / campaign_22 | Completed A/B that changed two things | `ab-test_32` changed flavour **and** composition, so the cup-count claim isn't isolated. The proposed test varies only the cup count. |
| **case_33** | Flipkart / campaign_19 | Peer creative (Meesho `ad_91`) | The peer ran in a different flight with a bundled discount, so its numbers aren't a fair benchmark. The peer's idea is turned into a proposed copy test on the client's `ad_85`. |
| **case_34** | Starbucks / campaign_03 | Video segment metrics, $0 budget | Compares CTA clicks per 100 playbacks: 0–3s → 7/980 = 0.71; selector 00:04–00:07.8 → 29/549 = 5.28. `allocations = []`. Uses `video-segment_443/444/473` on `delivery_520`. |
| **case_636 / 637** | GitHub Copilot / campaign_30 | Test costing vs. budget left after rollout | Same ads, different signed rollout caps (`ad-limit_69` $90 vs `ad-limit_70` $120). Two arms × $25 = $50. 636 fits ($60 left), 637 doesn't ($30, $20 short). The cheaper `ad_142` fails at 8.33% > 6%. Creative rec quotes the exact copy sentence from `ad_139`. |

### Trap patterns seen in the other sample questions
- **Wrong metric is the headline.** Installs (case_22 PUMA, case_31 GitHub), form submissions (case_06 Postman), individual lines vs. households (case_07), raw bookings vs. attended drives (case_18 Renault), scheduled vs. confirmed publishes (case_14 Fanout), order starts vs. delivered (case_20 Flipkart), CTA clicks vs. orders (case_34). → We need the outcome report's **measurement definition** to match `success_event`.
- **Not bookable.** Ineligible audience (02), archive/historic delivery (15 DraftKings, 29 LinkedIn overseas), closed market (04 Boston, 03 Twin Cities), dealer stopped (35 Renault), slots sold out (19 Amazon Chicago, 23 CHAGEE LA).
- **Timing.** Pending reports after `as_of`, and pending reports that also land after `decision_deadline` (01, 04, 13, 19).
- **Limit arithmetic.** `>=` floors (11, 14, 25, 29); a value exactly at the floor passes (25); what-if one more failure (08, 25, 27, 28); max tolerable failures (03); percentage-point cushion/gap (11, 21); pooled rates across cohorts (06, 07).
- **Caps.** Scope cap + ad-limit cap; which placement could still take $1 more (10, 31); spending order (16, 26, 35).
- **Creative reading.** Exact copy lines (09 Apple, 17 Amul, 30 Cursor); video timestamps (01, 34); still-image details (32).

---

## 4. ID namespaces observed (prefix → likely sqlite home)

| ID format | Example | Likely source |
| --- | --- | --- |
| `case_NN` | case_01 | request CSV + `case_scopes.sqlite` |
| `campaign_NN` | campaign_03 | request CSV, `ads.sqlite`, brief `.md` |
| `scope_NN` | scope_110 | `case_scopes.sqlite` (also referenced by deliveries) |
| `ad_NN` | ad_12 | `ads.sqlite` (client and peer, `ad_source`) |
| `ad-limit_NN` | ad-limit_01 | `ad_limits.sqlite` |
| `delivery_NN` | delivery_04 | `delivery_report.sqlite` |
| `outcome-report_NN` | outcome-report_02 | `outcome_reports.sqlite` |
| `secondary-report_NN` | secondary-report_01 | `secondary_reports.sqlite` |
| `ab-test_NN`, `arm_NN` | ab-test_01 / arm_01 | `ab_tests.sqlite` |
| `video-segment_NN` | video-segment_02 | `video_segment_metrics.sqlite` |

Outcome-report and secondary-report IDs appear in pairs per ad×scope, and outcome-report IDs are mostly even numbers (…_30, _32, _34). The odd ones may be superseded or alternate-definition snapshots (e.g. the “form submission” or “install” versions). **To verify when we open the DBs.**

---

## 5. Prediction: keys and joins we'll need to retrieve context

```
marketing_requests.case_id ──► case_scopes (scope_id, market/region, audience, language, placement,
                                            client|peer, eligible flag, spend cap, status/closed)
marketing_requests.campaign_id ──► campaign_briefs/*.md (match on "Campaign ID `campaign_NN`")
                              └──► ads (ad_id, campaign_id, ad_source, copy text, media path, creative tags)
scope_id ──► delivery_report (delivery_id, ad_id, scope_id, date, spend, impressions, clicks,
                              platform, device, audience dims, archive/historic flag?)
ad_id + scope_id ──► ad_limits (ad-limit_id, cap_usd / stock cap, signed date)
delivery_id ──► outcome_reports (outcome-report_id, success_event / measurement definition,
                                 qualifying count, published_at, window, status)
delivery_id ──► secondary_reports (secondary-report_id, metric name, numerator, denominator,
                                   review window, published_at / expected_at, status)
delivery_id ──► ab_tests (ab-test_id, arm_id, varied/held-fixed design, completed date)
delivery_id ──► video_segment_metrics (video-segment_id, start_ts, end_ts, starts, reached_end, cta_clicks)
```

### Filters every query needs
1. **Time:** `published_at <= as_of`. Separately, flag pending items whose `expected_at <= decision_deadline` as “revisit” candidates.
2. **Definition:** outcome report's measurement/success-event must equal the request `success_event`, and secondary metric name must equal `secondary_metric`.
3. **Eligibility:** client scope, eligible audience, not archived/closed, cap > 0.
4. **Pooling:** an ad×scope can have several deliveries (case_06 “two approved deliveries”). Sum spend and outcomes, and sum numerators and denominators. Never average the rates.

### Likely tools
- `get_request(case_id)`, `get_brief(campaign_id)`
- `get_case_scopes(case_id)` → eligible scopes + caps
- `get_deliveries(scope_id)` and `get_ad(ad_id)` (copy/media/tags/ad_source)
- `get_ad_limits(ad_id, scope_id)`
- `get_outcomes(delivery_ids, as_of, success_event)`, `get_secondary(delivery_ids, as_of, metric)`
- `get_ab_test(…)`, `get_video_segments(delivery_id)`
- A deterministic `compute_metrics` + `allocate` step (formulas in §2) so the LLM only does the narrative, creative and test-design parts.

### Open questions to settle when we open the sqlite files
- Where does eligibility live: a flag on the scope, or a separate audience match? How is an “archive” delivery marked?
- Is there a published/expected date on every report, and how is “blank” stored vs. 0?
- Are the odd-numbered outcome/secondary report IDs alternative definitions (installs, form fills) or superseded snapshots?
- Where does `outcome_value_usd` come from for the 16 `net_value` rows that leave it blank, and how is `incentive_cost_usd` applied?
- Are `ad_limits` keyed by (ad, scope) or by ad alone?

---

## 6. Join tests and answers to the open questions (sqlite pass)

Produced by `schema_map/scripts/04`–`13`. Full evidence is in `schema_map/catalog.json`; the plain-English version is in `schema_map/guide.md`.

### Section 5 joins, tested
| Predicted join | Result |
| --- | --- |
| `case_id` → case_scopes | ✅ 100% of scope rows match a request (scored + sample). Every request has 1–4 scopes; 45 case-less rows are peer scopes. |
| `campaign_id` → brief | ✅ 30/30 briefs matched on the ID written inside. Every request and ad campaign has a brief. |
| `campaign_id` → ads | ✅ 100%. All 2,110 client deliveries use an ad of the request's own campaign. |
| `scope_id` → delivery_report | ✅ 100%. 1,236/1,239 scopes have deliveries. Not quite the predicted shape: (ad, scope) almost always has **1** delivery. |
| `ad_id` + `scope_id` → ad_limits | ✅ Keyed by the **pair** (792/792 pairs delivered), with **1–3 versions** per pair (not predicted). |
| `delivery_id` → outcome / secondary / ab_tests / video | ✅ 100% each. |
| Filter: `published_at <= as_of` | ✅ The column is `reported_on`. Take the **latest snapshot** ≤ `as_of`; the samples cite exactly that, 539/539. |
| Filter: definition = `success_event` | ✅ Use `stage='outcome'` (always equals `success_event`). `stage='funnel'` holds the look-alike metrics. |
| Filter: eligibility | ✅ `case_scopes.eligible = 1` plus `max_spend_usd > 0`. |
| Pooling | ⚠️ Rare. Only 14 A/B arms pool 2 deliveries, and 4 of those include an **ineligible** delivery. |

### Answers to the open questions
- **Where does eligibility live? How is an archive marked?** In `case_scopes.eligible` (1/0) and `max_spend_usd` (0 = closed). There is no archive column. Archive, historic, overseas and other-language inventory appear as `eligible = 0` scopes, and closed markets as `eligible = 1` with a $0 cap.
- **Publication and expected dates; blank vs 0:**
  - Every report row has `reported_on`.
  - Pending ⇔ `count`/`numerator` is NULL **and** `settles_on` is set (62 + 77 rows, no exceptions).
  - A measured zero is stored as `0` (95 secondary rows).
- **Odd vs even report IDs:** ❌ My guess was wrong. ID parity has nothing to do with stage. Look-alike metrics are `stage='funnel'` rows, and versions are snapshots with different `reported_on`.
- **Where's `outcome_value_usd` for the 16 blank `net_value` rows?**
  - 6 rows: in the **question text**, per ad ("$22 per qualifying unit for ad_09 and $25…").
  - 10 rows (the ones with an `incentive_cost_usd`): in **`ad_limits.reason`**, "Contribution is $X per qualifying order", 2 rows per case. Ignore the "Next-cycle… Not approved" decoys.
  - The incentive is then subtracted per outcome.
- **Are `ad_limits` keyed by (ad, scope) or by ad?** By (ad, scope), with dated versions. Use the latest version with `effective_on` and `reported_on` ≤ `as_of`; both the scope cap and the ad-limit apply.

### Corrections to sections 1–5
- Section 4's "odd outcome-report IDs may be alternate definitions" is **disproved**.
- Section 5's predicted columns `published_at`/`expected_at` are really `reported_on`/`settles_on`. There's no archive flag, and creative tags have no separate column (they live in `ads.ad_copy`, `ads.cta`, the media files and the `ab_tests` text).
- `media_path` can hold 3 or 8 newline-separated paths (carousel ads).

### User decisions (2026-12-12)
- **A/B arms (Q2):** ineligible deliveries **don't count** when pooling an arm. This affects ab-test_219, _596, _52 and _541; those arms are no longer spend-balanced.
- **Eligible scope with no cap and no ad-limit (Q3, 18 scopes):** **bookable**, bounded by the campaign brief's budget. All 18 have a brief. Every request's `budget_usd` ($0–215) is ≤ its brief's testing allowance ($220–370), so in practice the request budget binds.
- **Ad-limit version timing (Q1):** **strict**, decided 2026-12-13: effective and reported ≤ `as_of`.
  - Versions published after `as_of` but by the deadline: 116 pairs across 74 cases, 25 of which would change the cap. All of them describe the *next* booking.
  - Versions known before `as_of` but effective later: they change no caps.
  - Source: `schema_map/scripts/17_decisions_probe.py`. Hand-off: `schema_map/Schema.md`.

---

## 7. Size

8 databases, each holding exactly **one table**. No foreign keys are declared anywhere (each DB is a separate file), so every cross-table link is checked or guessed. Produced by `schema_map/scripts/03_sizes.py`.

| Source | Table | Columns | Rows |
| --- | --- | --- | --- |
| ab_tests.sqlite | ab_tests | 7 | 210 |
| ad_limits.sqlite | ad_limits | 8 | 792 |
| ads.sqlite | ads | 7 | 221 |
| case_scopes.sqlite | case_scopes | 13 | 1,239 |
| delivery_report.sqlite | delivery_report | 9 | 2,155 |
| outcome_reports.sqlite | outcome_reports | 8 | 4,571 |
| secondary_reports.sqlite | secondary_reports | 8 | 2,193 |
| video_segment_metrics.sqlite | video_segment_metrics | 8 | 594 |
| marketing_requests.csv | (csv) | 13 | 500 |
| sample_marketing_requests.csv | (csv) | 13 | 37 |
| sample_output.csv | (csv) | 8 | 37 |
| output.csv | (csv, header only) | 8 | 0 |
| campaign_briefs/ | (markdown files) | – | 30 |
| media/ | (files) | – | 88 |
| **Total** | **8 tables + 4 CSVs** | **68 + 42** | **11,975 table rows** |
