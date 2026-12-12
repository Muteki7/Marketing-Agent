"""Step 12: classify ad_limits.reason into a status keyword and cross it with dates vs as_of.
Writes schema_map/out/adlimit_reason_status.json."""
import json, re
from collections import Counter, defaultdict
from common import load_all, OUT

d = load_all()
req = {r["case_id"]: r for r in d["all_requests"]}
scopes = {s["scope_id"]: s for s in d["case_scopes"]}

RULES = [("not_approved", r"not approved|not yet approved|unsigned|draft"),
         ("provisional", r"provisional|tentative|pending review|before (the )?review"),
         ("next_cycle", r"next[- ]cycle|next release|next inventory|future|upcoming"),
         ("revised", r"revis|updated|replac"),
         ("signed", r"signed|approved|cleared|clearance|current")]


def status(reason):
    for name, pat in RULES:
        if re.search(pat, reason, re.I):
            return name
    return "other"


grp = defaultdict(list)
for l in d["ad_limits"]:
    grp[(l["ad_id"], l["scope_id"])].append(l)
tab = Counter()
latest_eff = Counter()
money_terms = 0
for k, g in grp.items():
    c = scopes[k[1]]["case_id"]
    a = req[c]["as_of"]
    for l in g:
        tab[(status(l["reason"]), "eff<=as_of" if l["effective_on"] <= a else "eff>as_of")] += 1
        money_terms += bool(re.search(r"contribution is \$", l["reason"], re.I))
    vis = [l for l in g if l["effective_on"] <= a and l["reported_on"] <= a]
    if vis:
        latest_eff[status(max(vis, key=lambda l: (l["effective_on"], l["reported_on"]))["reason"])] += 1
    else:
        latest_eff["none visible"] += 1

R = dict(status_x_effective={str(k): v for k, v in sorted(tab.items())},
         status_of_latest_effective_version=dict(latest_eff), rows_with_contribution_terms=money_terms)
print("status x effective vs as_of:")
for k, v in sorted(tab.items()):
    print(f"   {k}: {v}")
print("status of the latest version with effective_on<=as_of and reported_on<=as_of (per pair):", dict(latest_eff))
print("rows carrying 'Contribution is $X':", money_terms)
others = [l["reason"][:100] for l in d["ad_limits"] if status(l["reason"]) == "other"]
print("unclassified reasons (sample):", len(others))
for o in list(dict.fromkeys(others))[:6]:
    print("   ", o)
(OUT / "adlimit_reason_status.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
