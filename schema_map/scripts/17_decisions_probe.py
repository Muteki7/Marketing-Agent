"""Probe for the user's decisions: Q3 (uncapped scopes vs brief budgets) and Q1/#2 (ad-limit version timing).
Read-only. Prints < 100 lines. Writes out/17_decisions_probe.json."""
import json, re
from collections import defaultdict
from common import load_all, load_briefs, OUT

d = load_all()
req = {r["case_id"]: r for r in d["all_requests"]}
print("request columns:", ", ".join(k for k in d["requests"][0] if not k.startswith("_")))
print("ad_limits columns:", ", ".join(d["ad_limits"][0].keys()))

# ---------- briefs: budget lines ----------
briefs = {}
for b in load_briefs():
    cid = b["labelled_ids"][0] if b["labelled_ids"] else None
    tot = re.search(r"\*\*Total budget\*\*\s*USD\s*([\d,\.]+)", b["text"])
    test = re.search(r"\*\*Testing allowance\*\*[^\n]*?USD\s*([\d,\.]+)", b["text"])
    other = [l.strip() for l in b["text"].split("## Budget", 1)[-1].splitlines()
             if l.strip().startswith("- **") and "Total budget" not in l and "Testing allowance" not in l
             and "Decision deadline" not in l]
    briefs[cid] = dict(file=b["file"], total=tot.group(1) if tot else None,
                       testing=test.group(1) if test else None, other_budget_lines=other)
print(f"\nbriefs parsed: {len(briefs)}; with total: {sum(1 for v in briefs.values() if v['total'])}; "
      f"with testing allowance: {sum(1 for v in briefs.values() if v['testing'])}")
extra = {k: v["other_budget_lines"] for k, v in briefs.items() if v["other_budget_lines"]}
print("briefs with extra budget lines:", len(extra))
for k, v in list(extra.items())[:4]:
    print("  ", k, "|", v[0][:110])

# ---------- Q3: eligible scopes, no cap, no ad-limit ----------
lim_pairs = defaultdict(list)
for l in d["ad_limits"]:
    lim_pairs[(l["ad_id"], l["scope_id"])].append(l)
scopes_with_lim = {s for (_, s) in lim_pairs}
deliv_by_scope = defaultdict(list)
for x in d["delivery_report"]:
    deliv_by_scope[x["scope_id"]].append(x)
sample_ids = {r["case_id"] for r in d["sample_requests"]}

q3 = []
for s in d["case_scopes"]:
    if s["case_id"] and s["eligible"] == 1 and s["max_spend_usd"] is None and s["scope_id"] not in scopes_with_lim:
        r = req.get(s["case_id"], {})
        camp = r.get("campaign_id")
        q3.append(dict(scope_id=s["scope_id"], case_id=s["case_id"], set=r.get("_set"), campaign_id=camp,
                       brief=briefs.get(camp, {}).get("file"), brief_total=briefs.get(camp, {}).get("total"),
                       brief_testing=briefs.get(camp, {}).get("testing"),
                       request_budget=r.get("remaining_budget_usd") or r.get("budget_usd"),
                       n_deliveries=len(deliv_by_scope[s["scope_id"]])))
print(f"\nQ3 eligible scopes with no cap and no ad-limit: {len(q3)}")
print(f"  with a brief: {sum(1 for x in q3 if x['brief'])}; in sample set: {sum(1 for x in q3 if x['set']=='sample')}")
print("  scope     case     campaign     brief_total testing req_budget deliveries")
for x in q3:
    print(f"  {x['scope_id']:<9} {x['case_id']:<8} {str(x['campaign_id']):<12} {str(x['brief_total']):>11} "
          f"{str(x['brief_testing']):>7} {str(x['request_budget']):>10} {x['n_deliveries']:>3}")

# ---------- #2: ad-limit version timing ----------
scope_case = {s["scope_id"]: s["case_id"] for s in d["case_scopes"]}
dl_col = "decision_deadline" if "decision_deadline" in d["requests"][0] else None
cats = defaultdict(list)
for pair, vers in lim_pairs.items():
    case = scope_case.get(pair[1])
    r = req.get(case)
    if not r:
        continue
    asof, dl = r["as_of"], (r.get(dl_col) if dl_col else None)
    vers = sorted(vers, key=lambda v: (v["effective_on"], v["reported_on"]))
    strict = [v for v in vers if v["effective_on"] <= asof and v["reported_on"] <= asof]
    strict_v = strict[-1] if strict else None
    # alternative A: known by as_of, effective by deadline
    altA = [v for v in vers if v["reported_on"] <= asof and dl and v["effective_on"] <= dl]
    # alternative B: published by deadline, effective by deadline
    altB = [v for v in vers if dl and v["reported_on"] <= dl and v["effective_on"] <= dl]
    a = altA[-1] if altA else None
    b = altB[-1] if altB else None
    for name, alt in (("A_announced_before_asof_effective_by_deadline", a), ("B_published_by_deadline", b)):
        if alt is not None and (strict_v is None or alt["limit_id"] != strict_v["limit_id"]):
            cats[name].append(dict(case=case, set=r["_set"], pair=pair, as_of=asof, deadline=dl,
                                   strict=(strict_v["limit_id"], strict_v["max_spend_usd"]) if strict_v else None,
                                   alt=(alt["limit_id"], alt["max_spend_usd"], alt["effective_on"], alt["reported_on"]),
                                   alt_reason=(alt.get("reason") or "")[:90],
                                   strict_reason=(strict_v.get("reason") or "")[:90] if strict_v else ""))
print(f"\n#2 pairs whose chosen limit would CHANGE vs strict rule (effective<=as_of and reported<=as_of):")
for k, v in cats.items():
    cases = sorted({x["case"] for x in v})
    print(f"  {k}: {len(v)} pairs, {len(cases)} cases (sample cases: {sum(1 for x in v if x['set']=='sample')} pairs)")
    up = sum(1 for x in v if x["strict"] and x["alt"][1] is not None and x["strict"][1] is not None and x["alt"][1] > x["strict"][1])
    dn = sum(1 for x in v if x["strict"] and x["alt"][1] is not None and x["strict"][1] is not None and x["alt"][1] < x["strict"][1])
    none = sum(1 for x in v if x["strict"] is None)
    print(f"     alt cap higher: {up}, lower: {dn}, strict has no visible version: {none}")
    for x in v[:2]:
        print(f"     e.g. {x['case']} {x['pair']} as_of {x['as_of']} deadline {x['deadline']}")
        print(f"        strict -> {x['strict']} | {x['strict_reason']}")
        print(f"        alt    -> {x['alt']} | {x['alt_reason']}")

json.dump(dict(briefs=briefs, q3=q3, timing={k: v for k, v in cats.items()}), open(OUT / "17_decisions_probe.json", "w"),
          indent=1, default=str)
print("\nwrote out/17_decisions_probe.json")
