# Schema hand-off: data access for the allocation agent

**For:** the agent that builds the tools the solver will use to fetch evidence for each request.
**From:** the schema-mapping session of 2026-12-12. No cases were solved in that session.
**Status:** the data model is mapped and checked, and every business rule here is decided. The build design (tools, seams, gates) is in `schema_map/build_approach.md`.

Read alongside:
- `problem_statement.md`, the task and the output contract
- `dataset/output_json.md`, the JSON fields to emit
- `schema_map/guide.md`, the plain-English version with SQL examples
- `schema_map/catalog.json`, every link with its evidence (it's large, so query it rather than reading it whole)

---

## 1. What you are building tools for

- **The input:** each scored request (`dataset/marketing_requests.csv`, 500 rows) asks how to spend a small budget across a client's ads and markets.
- **The output:** an allocation record that cites the record IDs behind every claim.
- **What the tools must return:** for one `case_id`, the evidence visible at that case's `as_of`, already filtered by the rules in §5, with every row's primary key kept so the solver can cite it.

**Hard requirements for every tool:**
1. **Open databases read-only:** `sqlite3.connect("file:<path>?mode=ro", uri=True)`. Never write to `dataset/`.
2. **Take `case_id` (or IDs derived from it) and the case's `as_of`.** Filter dates inside the tool. Never leave the solver to remember the cutoff.
3. **Return primary keys** (`report_id`, `limit_id`, `delivery_id`, `scope_id`, `ad_id`, `segment_report_id`, `comparison_id`) with each row.
4. **Keep output small.** Return aggregates and only the rows a case needs. A case touches only 1–4 scopes and a handful of deliveries.

---

## 2. Sources

| Source | File | PK | Rows | Columns |
| --- | --- | --- | ---: | --- |
| Requests (scored) | `dataset/marketing_requests.csv` | `case_id` | 500 | case_id, campaign_id, question, as_of, decision_deadline, budget_usd, objective, success_event, outcome_value_usd, incentive_cost_usd, secondary_metric, secondary_operator, secondary_limit_pct |
| Requests (samples) | `dataset/sample_marketing_requests.csv` | `case_id` | 37 | same columns |
| Worked answers | `dataset/sample_output.csv` | `case_id` | 37 | reference outputs, used as test fixtures (§7) |
| Briefs | `dataset/campaign_briefs/*.md` | `campaign_NN` written inside each file (``**Campaign ID** `campaign_03` ``); **match by this, not by file name** | 30 | goal, primary metric, qualifying outcome, `Total budget`, `Testing allowance`, deadline wording |
| case_scopes | `dataset/case_scopes.sqlite` | scope_id | 1,239 | scope_id, case_id, country, region, audience, platform, channel, device, os, language, age_band, eligible, max_spend_usd |
| delivery_report | `dataset/delivery_report.sqlite` | delivery_id | 2,155 | delivery_id, scope_id, delivery_date, impressions, clicks, interactions, video_starts, spend_usd, ad_id |
| ads | `dataset/ads.sqlite` | ad_id | 221 | ad_id, campaign_id, ad_copy, cta, media_path, ad_source (`campaign`/`peer`), brand |
| ad_limits | `dataset/ad_limits.sqlite` | limit_id | 792 | limit_id, scope_id, ad_id, max_spend_usd, remaining_capacity, effective_on, reported_on, reason |
| outcome_reports | `dataset/outcome_reports.sqlite` | report_id | 4,571 | report_id, delivery_id, event, stage (`outcome`/`funnel`), count, reported_on, settles_on, measurement_definition |
| secondary_reports | `dataset/secondary_reports.sqlite` | report_id | 2,193 | report_id, delivery_id, metric, numerator, denominator, window_days, reported_on, settles_on |
| ab_tests | `dataset/ab_tests.sqlite` | (comparison_id, arm_id, delivery_id) | 210 | comparison_id, arm_id, delivery_id, assignment_method, changed_element, held_fixed, reported_on |
| video_segment_metrics | `dataset/video_segment_metrics.sqlite` | segment_report_id | 594 | segment_report_id, delivery_id, segment_start_ms, segment_end_ms, playbacks_at_start, playbacks_at_end, cta_clicks, reported_on |
| Media | `dataset/media/` (jpg, mp4) | path | 88 files | referenced by `ads.media_path` |

**Notes on the sources:**
- Each `.sqlite` file holds one table with the same name.
- **No foreign keys are declared anywhere.** The links in §3 were verified by matching values.
- Dates are ISO text (`YYYY-MM-DD`), so string comparison works.

---

## 3. Join map: verified links only

```
request ─case_id─► case_scopes ─scope_id─► delivery_report ─ad_id─► ads ─media_path─► media/
   │                                             │ delivery_id
   └─campaign_id─► brief (ID inside file)        ├─► outcome_reports      (1–4 rows/delivery)
                                                 ├─► secondary_reports    (1–3 rows/delivery)
ad_limits ─(ad_id, scope_id)─► delivery_report   ├─► ab_tests             (≤1 arm/delivery)
                                                 └─► video_segment_metrics (mp4 only, 2–4 segments)
```

| Link | Key | Match | Shape |
| --- | --- | --- | --- |
| request → case_scopes | `case_id` | 100%; every request has ≥1 eligible scope | 1 → 1–4 scopes |
| request → brief | `campaign_id` | 30/30 briefs | many → 1 |
| case_scopes → delivery_report | `scope_id` | 100% | 1 → many |
| delivery_report → ads | `ad_id` | 100%; client deliveries always use an ad of the request's campaign (2,110/2,110) | many → 1 |
| outcome / secondary / ab / video → delivery_report | `delivery_id` | 100% | see diagram |
| ad_limits → delivery_report | the **pair** (`ad_id`, `scope_id`); never join on `ad_id` alone | 792/792 | 1 pair → 1–3 versions |
| ads.media_path → files | split the cell on newlines (carousels hold 3 or 8 paths) | 88/88, none missing | many ↔ many |

**Don't join on these:**
- **Region or city names** from the question text. 100 cases have the same city in both an eligible and an ineligible scope.
- **`ab-test_N` → `case_N` naming.** It holds 98/98, but it's a convention. Reach A/B tests through the case's `delivery_id`s.
- **Report-ID numbering.** It has no meaning.

**Peer data:**
- 45 scopes have `case_id IS NULL`. Those are where the 14 `ad_source='peer'` ads ran.
- Peers connect to a client only through `ads.campaign_id`.
- Use them for creative ideas or benchmarks, never as bookable inventory.

**Cross-file SQL** works with `ATTACH DATABASE 'file:dataset/x.sqlite?mode=ro' AS x;`. Working examples are in `schema_map/scripts/16_guide_examples.sql.py`.

---

## 4. Suggested tool surface

> **Superseded for the build** by `build_approach.md`. There, code puts most of these lookups into one prefetched case file (§3, S1), and the model gets only the drill-down tools in §5.2. The table below is still the list of queries `db.py` needs.

The solver should never have to write SQL. These are suggested tools; names are yours to choose.

| Tool | Input | Returns |
| --- | --- | --- |
| `get_request` | case_id | the CSV row, with numbers parsed; the case's `as_of` and `decision_deadline` for every other call |
| `get_brief` | campaign_id | brief text plus parsed `total_budget` and `testing_allowance` |
| `get_scopes` | case_id | every scope of the case with `eligible` and `max_spend_usd`, plus an `ineligible_reason_hint` (audience, language or country differs from the eligible scopes, or a $0 cap) |
| `get_deliveries` | case_id, eligible_only=True | delivery rows joined to the ad (copy, CTA, media type) and scope (region, audience) |
| `get_outcomes` | case_id | per delivery: the latest visible `stage='outcome'` snapshot for `success_event`, marked as measured, pending (with `settles_on`) or missing |
| `get_secondary` | case_id | per delivery: the latest visible snapshot for the request's `secondary_metric`, with the rate and a pass/fail/unknown verdict against operator and limit |
| `get_ad_limits` | case_id (strict version rule, §5.3) | per (ad, scope) pair: the version in force, with `limit_id`, cap, `remaining_capacity` and `reason`, plus flags for hard stops and finance terms |
| `get_caps` | case_id | effective room per (ad, scope) pair and per scope after §5.4, so the solver can't over-allocate |
| `get_ab_tests` | case_id | comparisons touching the case's deliveries: arms, pooled metrics per arm (eligible deliveries only, §5.5), changed and held-fixed text |
| `get_video_segments` | delivery_id | segments with CTA clicks per 100 playbacks; the video's length from the file header |
| `get_media_info` | ad_id | file name, type, size, dimensions and duration only, never the content |
| `summarize_case` | case_id | one-call bundle of the above, small enough for a prompt |

---

## 5. Business rules the tools must enforce

### 5.1 Time and snapshots
- **Cutoff:** a row is visible only if its `reported_on <= as_of`.
- **Reports are snapshots.** For each (delivery, event) or (delivery, metric), take the latest visible row (`ROW_NUMBER() OVER (PARTITION BY delivery_id, event ORDER BY reported_on DESC)`). The samples cite exactly that row: 269/269 outcome and 270/270 secondary.
  - Example: `delivery_649` showed 90 orders on 09-14, then a corrected 83 on 09-25.
- **Pending:** `count` (or `numerator`) is NULL **and** `settles_on` is set. That holds for all 62 outcome and all 77 secondary pending rows.
  - Report `settles_on` against `decision_deadline`: on or before it means "revisit"; after it, the value can't inform this decision.
- **Zero vs NULL:** `0` is a measured value and can pass a limit. NULL can never pass.

### 5.2 Metric definitions
- **Primary metric:** only rows with `stage='outcome'`, where `event` always equals `success_event`. **`stage='funnel'` rows are traps** (installs, form fills, order starts) that the questions often headline.
- **Secondary metric:** filter `metric = secondary_metric`. 30 decoy rows have different metric names.
- **Comparison:** `secondary_operator` is `<=` in 490 requests and `>=` in 10. A value exactly at the limit passes.
- **Pooling:** add up counts, never average rates. Cost per outcome = Σspend / Σoutcomes; rate = Σnumerator / Σdenominator.

### 5.3 Ad-limit version in force: decided, strict (2026-12-13)
- **Rule (strict):** use the latest version with `effective_on <= as_of` **and** `reported_on <= as_of`.
  - Example: case_50, `ad_01` @ `scope_287`. `ad-limit_10` ($47, signed, 01-26) applies. `ad-limit_11` ($42, published 01-28, after as_of 01-27) does not.
- **What's at stake:**
  - **Versions published after `as_of` but on or before the deadline:** 116 pairs across 74 cases. Only 25 would change the cap (20 lower, 5 higher). None are in the sample set.
  - **What those versions say:** all 116 talk about the *next* booking ("Next booking proposal…", "Revised placement clearance after the next inventory check", "Next-cycle finance revision… Not approved for the current booking"). That supports the strict rule.
  - **Versions known before `as_of` that take effect by the deadline:** these change **no** caps.
- **The user chose strict.** The alternatives were considered and rejected.

### 5.4 Eligibility and caps
- **Bookable:** `case_scopes.case_id = <case>` **and** `eligible = 1`.
  - There's no archive or closed column. Archive, foreign-market or other-language inventory shows up as `eligible = 0`.
  - An eligible scope with `max_spend_usd = 0` is **closed** (29 scopes).
- **Caps that apply together:** fund ≤ min(remaining request budget, scope room, ad-limit in force).
  - Ad-limits in one scope share that scope's room. In case_16, London's $75 cap minus $30 on `ad_69` leaves $45 for `ad_70`.
- **Decided: eligible scope with no scope cap and no ad-limit (18 scopes).**
  - They remain **bookable**. Bound them by the **budget in the campaign brief** (see `get_brief`).
  - In practice the request's own `budget_usd` ($0–215 across all 537 requests) is always ≤ the brief's testing allowance ($220–370), so the request budget is the cap that binds. Still return the brief figure as the cited cap source.
- **Free-text `reason` on ad_limits** can carry:
  - unit capacity (`remaining_capacity`, 18 rows)
  - hard stops, e.g. "The creative names the other market's parlour."
  - finance terms (§5.6)

  Surface it as text and as a keyword flag. Don't let the solver ignore it.

### 5.5 A/B tests
- Use only comparisons with `reported_on <= as_of`. Every A/B row already meets this.
- **Decided: ineligible deliveries never count.** When pooling an arm, drop any delivery whose scope has `eligible = 0`.
- **Affected comparisons:** `ab-test_219`, `_596`, `_52` and `_541` each have one arm with a delivery in an "Open prospecting outside the assigned…" scope. After dropping it, the arms are no longer spend-balanced. Return a flag such as `arm_unbalanced_after_eligibility_filter` so the solver can weaken its conclusion.

### 5.6 Value terms (net-value objectives)
- **Formula:** net value = outcomes × (value per outcome − incentive per outcome, if any) − spend. The samples rank by net value per dollar.
- **Value per outcome comes from one of three places, in this order:**
  1. **CSV:** `outcome_value_usd`.
  2. **Question text:** a value given per ad ("$22 per qualifying unit for ad_09 and $25 for…"), in 6 requests.
  3. **`ad_limits.reason`:** "Signed account finance terms… Contribution is $X per qualifying order". This applies to the 10 requests with `incentive_cost_usd`, with 2 rows each. Ignore "Next-cycle finance revision… Not approved for the current booking."

### 5.7 Video
- Segment times are milliseconds from the start of the original mp4. All 594 fall within the video's length.
- Rate = `cta_clicks / playbacks_at_start`.
  - Example: `delivery_520` (case_34): 0.71 per 100 at 0–3 s vs 5.28 per 100 at 4.0–7.8 s.
- `video_starts` is non-null only for mp4 ads.

---

## 6. Data traps the tools must neutralise

| Trap | Guard |
| --- | --- |
| Funnel events look like the goal | Filter `stage='outcome'` and `event = success_event` |
| Decoy secondary metrics | Filter `metric = secondary_metric` |
| Old or replaced snapshots | Take the latest row with `reported_on <= as_of` |
| Rows reported after `as_of` (54 outcome, 71 secondary, 116 ad-limit) | Date filter inside every tool |
| Pending rows read as zero | Return `status: pending` and `settles_on`, never 0 |
| Same city, different eligibility | Use `case_id` and `eligible` only |
| Ad-limit joined on `ad_id` alone | Join on (ad_id, scope_id) |
| Carousel media cells | Split on newlines |
| 42 deliveries without outcome rows | All are in ineligible scopes; filter them out first |
| Peer ads | `ad_source='peer'` and scope `case_id IS NULL`; benchmark only |

---

## 7. How to verify your tools

- **Fixtures:** the 37 sample cases in `sample_marketing_requests.csv` with answers in `sample_output.csv`. Earlier checks reproduced:
  - spend and qualifying outcomes: 266/266
  - cited report versions: 269/269 outcome and 270/270 secondary
  - allocations inside eligible scopes and within caps: 59/59
- **Known gaps in the fixtures:** they never cite a multi-version ad-limit (§5.3) or a pooled delivery (§5.5). Write explicit unit tests for those paths, using case_50 and ab-test_219.
- **Reference scripts:** `schema_map/scripts/08_validate_samples.py` and `16_guide_examples.sql.py` already implement most of these filters and can be ported. `common.py` holds the read-only loaders and the brief-ID regex.

---

## 8. Open items

| # | Item | State |
| --- | --- | --- |
| 1 | Ineligible deliveries in A/B arms | **Decided:** excluded (§5.5) |
| 2 | Ad-limit version timing | **Decided:** strict (§5.3) |
| 3 | Eligible scope with no cap and no ad-limit | **Decided:** bookable, bounded by the brief budget (§5.4) |
| 4 | `ad_limits.reason` parsing | Keyword-based (guessed link); keep it tolerant and return the raw text |
| 5 | `graph.html` | Not yet checked visually in a browser |
