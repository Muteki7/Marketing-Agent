"""Step 16: run the example SQL used in schema_map/guide.md (all databases attached read-only) on case_01,
so every example in the guide is known to run. Prints at most 8 rows per query."""
import sqlite3
from common import DS

con = sqlite3.connect("file::memory:?cache=shared", uri=True)
for alias, f in [("cs", "case_scopes"), ("dr", "delivery_report"), ("ad", "ads"), ("al", "ad_limits"),
                 ("orp", "outcome_reports"), ("sr", "secondary_reports"), ("ab", "ab_tests"), ("vs", "video_segment_metrics")]:
    con.execute(f"ATTACH DATABASE 'file:{(DS / (f + '.sqlite')).as_posix()}?mode=ro' AS {alias}")

Q = {
"1_scopes_for_case": """
SELECT scope_id, region, audience, eligible, max_spend_usd
FROM cs.case_scopes WHERE case_id = 'case_01' ORDER BY eligible DESC, scope_id""",
"2_deliveries_in_eligible_scopes": """
SELECT d.delivery_id, d.ad_id, a.ad_source, s.region, d.delivery_date, d.spend_usd
FROM cs.case_scopes s
JOIN dr.delivery_report d ON d.scope_id = s.scope_id
JOIN ad.ads a            ON a.ad_id    = d.ad_id
WHERE s.case_id = 'case_01' AND s.eligible = 1 ORDER BY d.delivery_id""",
"3_latest_outcome_snapshot_at_cutoff": """
WITH visible AS (
  SELECT o.*, ROW_NUMBER() OVER (PARTITION BY o.delivery_id, o.event ORDER BY o.reported_on DESC) AS rn
  FROM orp.outcome_reports o
  WHERE o.reported_on <= '2026-06-05'                       -- as_of
    AND o.stage = 'outcome'
    AND o.event = 'first_fulfilled_attributed_app_order')   -- success_event
SELECT v.report_id, v.delivery_id, v.count, v.reported_on, v.settles_on
FROM visible v JOIN dr.delivery_report d ON d.delivery_id = v.delivery_id
JOIN cs.case_scopes s ON s.scope_id = d.scope_id
WHERE v.rn = 1 AND s.case_id = 'case_01' AND s.eligible = 1 ORDER BY v.delivery_id""",
"4_latest_secondary_snapshot_at_cutoff": """
WITH visible AS (
  SELECT r.*, ROW_NUMBER() OVER (PARTITION BY r.delivery_id, r.metric ORDER BY r.reported_on DESC) AS rn
  FROM sr.secondary_reports r
  WHERE r.reported_on <= '2026-06-05' AND r.metric = 'seven_day_uninstall_rate')
SELECT v.report_id, v.delivery_id, v.numerator, v.denominator,
       ROUND(100.0 * v.numerator / v.denominator, 2) AS rate_pct, v.settles_on
FROM visible v JOIN dr.delivery_report d ON d.delivery_id = v.delivery_id
JOIN cs.case_scopes s ON s.scope_id = d.scope_id
WHERE v.rn = 1 AND s.case_id = 'case_01' AND s.eligible = 1 ORDER BY v.delivery_id""",
"5_ad_limit_versions_case_50": """
SELECT limit_id, ad_id, scope_id, effective_on, reported_on, max_spend_usd,
       CASE WHEN effective_on <= '2026-01-27' AND reported_on <= '2026-01-27' THEN 'visible' ELSE 'future' END AS at_cutoff
FROM al.ad_limits WHERE ad_id = 'ad_01' AND scope_id = 'scope_287' ORDER BY effective_on""",
"6_ab_test_arms_pooled": """
SELECT t.comparison_id, t.arm_id, COUNT(*) AS deliveries, SUM(d.spend_usd) AS spend,
       GROUP_CONCAT(d.delivery_id || ' elig=' || s.eligible, '; ') AS parts
FROM ab.ab_tests t JOIN dr.delivery_report d ON d.delivery_id = t.delivery_id
JOIN cs.case_scopes s ON s.scope_id = d.scope_id
WHERE t.comparison_id IN ('ab-test_01', 'ab-test_219') GROUP BY t.comparison_id, t.arm_id""",
"7_video_segments_case_34": """
SELECT v.segment_report_id, v.delivery_id, v.segment_start_ms, v.segment_end_ms,
       v.playbacks_at_start, v.cta_clicks, ROUND(100.0 * v.cta_clicks / v.playbacks_at_start, 2) AS cta_per_100
FROM vs.video_segment_metrics v WHERE v.delivery_id = 'delivery_520' ORDER BY v.segment_start_ms""",
}

for name, sql in Q.items():
    cur = con.execute(sql)
    rows = cur.fetchall()
    print(f"## {name}  ({len(rows)} rows)  cols={[c[0] for c in cur.description]}")
    for r in rows[:8]:
        print("   ", tuple(str(x)[:38] for x in r))
