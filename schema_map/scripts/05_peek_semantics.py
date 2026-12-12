"""Step 5: understand what the free-text / flag columns mean. Prints a few truncated distinct values only."""
from collections import Counter
from common import load_all

d = load_all()


def show(label, vals, k=3, n=110):
    vals = [v for v in dict.fromkeys(vals) if v not in (None, "")][:k]
    print(f"- {label}:")
    for v in vals:
        s = str(v).replace("\n", " ")
        print("    ", s if len(s) <= n else s[:n] + "…")


ab = [r for r in d["ab_tests"] if r["comparison_id"] == "ab-test_01"]
for r in ab:
    print(f"ab-test_01 {r['arm_id']} {r['delivery_id']} reported_on={r['reported_on']}")
show("ab_tests.changed_element (ab-test_01)", [r["changed_element"] for r in ab], 2, 160)
show("ab_tests.held_fixed", [r["held_fixed"] for r in ab], 1, 160)
show("ab_tests.assignment_method", [r["assignment_method"] for r in ab], 1, 160)
show("ad_limits.reason", [r["reason"] for r in d["ad_limits"]][::97], 5, 150)
rc = [r for r in d["ad_limits"] if r["remaining_capacity"] is not None]
show("ad_limits.reason where remaining_capacity set", [f"cap={r['remaining_capacity']} max=${r['max_spend_usd']} :: {r['reason']}" for r in rc], 3, 150)
print("- outcome_reports stage x has_definition:",
      Counter((r["stage"], r["measurement_definition"] is not None) for r in d["outcome_reports"]))
show("outcome_reports.measurement_definition", [r["measurement_definition"] for r in d["outcome_reports"]][::60], 4, 150)
print("- outcome_reports events (top 8 by rows):", Counter(r["event"] for r in d["outcome_reports"]).most_common(8))
nocase = [r for r in d["case_scopes"] if not r["case_id"]]
print("- case_scopes with null case_id:", len(nocase), "eligible values:", Counter(r["eligible"] for r in nocase),
      "max_spend:", Counter(r["max_spend_usd"] for r in nocase).most_common(3))
print("- case_scopes eligible x has_max_spend:",
      Counter((r["eligible"], r["max_spend_usd"] is not None) for r in d["case_scopes"]))
print("- ads ad_source x has_media:", Counter((r["ad_source"], bool(r["media_path"])) for r in d["ads"]))
print("- ads media extensions:", Counter((r["media_path"] or "").rsplit(".", 1)[-1] for r in d["ads"] if r["media_path"]))
