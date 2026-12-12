"""Step 6: test the structural joins predicted in Data_traverse.md section 5.
Writes schema_map/out/joins.json. Prints < 100 lines."""
import json
from collections import Counter, defaultdict
from common import load_all, load_briefs, link_stats, OUT

d = load_all()
R = {}
req = {r["case_id"]: r for r in d["all_requests"]}
scopes = {s["scope_id"]: s for s in d["case_scopes"]}
ads = {a["ad_id"]: a for a in d["ads"]}
dels = {x["delivery_id"]: x for x in d["delivery_report"]}

# A. request -> case_scopes
R["requests_to_scopes"] = link_stats(d["case_scopes"], "case_id", d["all_requests"], "case_id")
per_case = Counter(s["case_id"] for s in d["case_scopes"] if s["case_id"])
elig_per_case = Counter(s["case_id"] for s in d["case_scopes"] if s["eligible"] == 1)
no_scope = [c for c in req if c not in per_case]
no_elig = [c for c in req if c not in elig_per_case]
R["scopes_per_case"] = dict(min=min(per_case.values()), max=max(per_case.values()),
                            dist=sorted(Counter(per_case.values()).items()),
                            requests_without_scope=no_scope, requests_without_eligible_scope=no_elig[:10],
                            n_requests_without_eligible_scope=len(no_elig))
print("A. case_scopes.case_id -> requests(scored+sample):", R["requests_to_scopes"]["match_rate"],
      "unmatched", R["requests_to_scopes"]["unmatched_rows"], "|", R["requests_to_scopes"]["card_short"])
print("   scopes per case dist:", R["scopes_per_case"]["dist"], "| requests w/o scope:", len(no_scope),
      "| w/o eligible scope:", len(no_elig), no_elig[:5])

# B. the 45 case-less scopes: what runs there?
nocase = {s["scope_id"] for s in d["case_scopes"] if not s["case_id"]}
src = Counter(ads[x["ad_id"]]["ad_source"] for x in d["delivery_report"] if x["scope_id"] in nocase)
src_all = Counter((ads[x["ad_id"]]["ad_source"], scopes[x["scope_id"]]["case_id"] is None) for x in d["delivery_report"])
R["caseless_scopes"] = dict(n=len(nocase), delivery_ad_sources=dict(src),
                            ad_source_x_caseless=[[list(k), v] for k, v in src_all.items()])
print("B. caseless scopes:", len(nocase), "deliveries there by ad_source:", dict(src),
      "| (ad_source, caseless) over all deliveries:", dict(src_all))

# C. briefs matched by the campaign ID written inside
briefs = load_briefs()
bad = [b["file"] for b in briefs if len(b["labelled_ids"]) != 1]
b2c = {b["labelled_ids"][0]: b["file"] for b in briefs if len(b["labelled_ids"]) == 1}
camp_req = set(r["campaign_id"] for r in d["all_requests"])
camp_ads = set(a["campaign_id"] for a in d["ads"])
R["briefs"] = dict(n=len(briefs), briefs_without_single_label=bad, distinct_ids=len(b2c),
                   requests_campaigns_without_brief=sorted(camp_req - set(b2c)),
                   briefs_not_in_requests=sorted(set(b2c) - camp_req),
                   ads_campaigns_without_brief=sorted(camp_ads - set(b2c)),
                   map=b2c)
print("C. briefs:", len(briefs), "single-label:", len(briefs) - len(bad), "distinct ids:", len(b2c),
      "| req campaigns w/o brief:", R["briefs"]["requests_campaigns_without_brief"],
      "| ads campaigns w/o brief:", R["briefs"]["ads_campaigns_without_brief"])
print("   brief file -> id (first 6):", list(b2c.items())[:6])
# brand name vs brief file name check: brand of client ads per campaign
brand_by_camp = defaultdict(Counter)
for a in d["ads"]:
    if a["ad_source"] == "campaign":
        brand_by_camp[a["campaign_id"]][a["brand"]] += 1
mism = [(c, f, dict(brand_by_camp[c])) for c, f in b2c.items()
        if not any(f.split(".")[0].replace("-", "").lower()[:4] in b.lower().replace(" ", "").replace("&", "and").replace("'", "")
                   for b in brand_by_camp[c])]
R["briefs"]["filename_vs_client_brand_mismatch"] = mism
print("   brief filename vs client-ad brand mismatches:", mism[:5])

# D. campaign consistency: request.campaign == ad.campaign along case->scope->delivery->ad
cons = Counter()
for x in d["delivery_report"]:
    s = scopes[x["scope_id"]]
    a = ads[x["ad_id"]]
    if not s["case_id"]:
        cons[(a["ad_source"], "caseless scope")] += 1
        continue
    same = req[s["case_id"]]["campaign_id"] == a["campaign_id"]
    cons[(a["ad_source"], "same campaign" if same else "DIFFERENT campaign")] += 1
R["campaign_consistency"] = [[list(k), v] for k, v in cons.items()]
print("D. delivery: (ad_source, request.campaign==ad.campaign):", dict(cons))

# E. ad_limits keys
pairs_del = set((x["ad_id"], x["scope_id"]) for x in d["delivery_report"])
lim_pairs = Counter((l["ad_id"], l["scope_id"]) for l in d["ad_limits"])
R["ad_limits"] = dict(
    pair_in_delivery=sum(1 for l in d["ad_limits"] if (l["ad_id"], l["scope_id"]) in pairs_del),
    rows=len(d["ad_limits"]), distinct_pairs=len(lim_pairs),
    versions_per_pair=sorted(Counter(lim_pairs.values()).items()),
    scope_eligible=dict(Counter(scopes[l["scope_id"]]["eligible"] for l in d["ad_limits"])),
    ad_campaign_matches_case=dict(Counter(
        (req[scopes[l["scope_id"]]["case_id"]]["campaign_id"] == ads[l["ad_id"]]["campaign_id"])
        if scopes[l["scope_id"]]["case_id"] else "caseless" for l in d["ad_limits"])),
    effective_after_reported=sum(1 for l in d["ad_limits"] if l["effective_on"] > l["reported_on"]),
)
print("E. ad_limits: (ad,scope) pair has delivery:", R["ad_limits"]["pair_in_delivery"], "/", len(d["ad_limits"]),
      "| distinct pairs:", len(lim_pairs), "versions/pair:", R["ad_limits"]["versions_per_pair"])
print("   scope eligible:", R["ad_limits"]["scope_eligible"], "| ad campaign == case campaign:",
      R["ad_limits"]["ad_campaign_matches_case"], "| effective_on > reported_on:", R["ad_limits"]["effective_after_reported"])

# H. ab_tests arms
by_cmp = defaultdict(list)
for t in d["ab_tests"]:
    by_cmp[t["comparison_id"]].append(t)
arms = Counter(len(set(t["arm_id"] for t in v)) for v in by_cmp.values())
dpa = Counter(len(v) for v in by_cmp.values())
same_scope = Counter(len(set(dels[t["delivery_id"]]["scope_id"] for t in v)) == 1 for v in by_cmp.values())
same_case = Counter(len(set(scopes[dels[t["delivery_id"]]["scope_id"]]["case_id"] for t in v)) for v in by_cmp.values())
same_ad = Counter(len(set(dels[t["delivery_id"]]["ad_id"] for t in v)) for v in by_cmp.values())
cmp_scopes_case = Counter(bool(scopes[dels[t["delivery_id"]]["scope_id"]]["case_id"]) for t in d["ab_tests"])
R["ab_tests"] = dict(comparisons=len(by_cmp), arms_per_cmp=dict(arms), deliveries_per_cmp=dict(dpa),
                     all_arms_same_scope=dict(same_scope), distinct_cases_per_cmp=dict(same_case),
                     distinct_ads_per_cmp=dict(same_ad), arm_scope_has_case=dict(cmp_scopes_case))
print("H. ab_tests:", len(by_cmp), "comparisons | arms/cmp", dict(arms), "| deliveries/cmp", dict(dpa))
print("   arms share one scope:", dict(same_scope), "| distinct cases/cmp:", dict(same_case),
      "| distinct ads/cmp:", dict(same_ad))

# I. video segments vs media type
vs_del = set(v["delivery_id"] for v in d["video_segment_metrics"])
ext = Counter((ads[dels[x]["ad_id"]]["media_path"] or "none").rsplit(".", 1)[-1] for x in vs_del)
vstart = Counter(dels[x]["video_starts"] is not None for x in vs_del)
seg_per = Counter(Counter(v["delivery_id"] for v in d["video_segment_metrics"]).values())
R["video_segments"] = dict(deliveries=len(vs_del), media_ext_of_ad=dict(ext), delivery_has_video_starts=dict(vstart),
                           segments_per_delivery=sorted(seg_per.items()))
print("I. video segments:", len(vs_del), "deliveries | ad media ext:", dict(ext), "| delivery.video_starts set:",
      dict(vstart), "| segs/delivery:", sorted(seg_per.items()))
vid_del = Counter(((ads[x["ad_id"]]["media_path"] or "").endswith(".mp4"), x["video_starts"] is not None) for x in d["delivery_report"])
print("   all deliveries (ad is mp4, video_starts set):", dict(vid_del))
R["video_starts_vs_mp4"] = [[list(k), v] for k, v in vid_del.items()]

(OUT / "joins.json").write_text(json.dumps(R, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
