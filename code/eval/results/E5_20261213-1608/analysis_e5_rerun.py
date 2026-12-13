"""E5 rerun checks (no model calls). Run from the repository root:

  python code/eval/results/E5_20261213-1608/analysis_e5_rerun.py

1. every case file recorded in the batch (run.py's case_file event: counts and JSON length) vs a single-thread
   rebuild; the S3 prompt's case-file JSON vs the rebuild, field by field (catches same-length corruption)
2. case_54: S2 interpretation, code allocation, plan allocation, comparisons, first-submit violations
3. case_50: S2 test_result_needed_by, the proposed test's fits_deadline, and the rationale's deadline wording
4. labels, first-submit violations, protocol events, judge verdicts and non-pass reasons
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "code"))

import db as dbmod  # noqa: E402
from eval.rundata import load_run  # noqa: E402
from eval.sets import resolve  # noqa: E402
from policy import allocate  # noqa: E402

RUN = json.loads((HERE / "config.json").read_text(encoding="utf-8"))["run_ids"][0]
RD = ROOT / "code" / "runs" / RUN
run = load_run(RUN)
CASES = resolve("probe8")
HEAD = "# Case file (code-built from the records visible at as_of)\n"


def events(p):
    return [json.loads(x) for x in open(p, encoding="utf-8")] if p.exists() else []


out = {"run_id": RUN}

# 1. case files
cfcheck = {}
for c in CASES:
    ev = events(RD / "traces" / f"{c}.jsonl")
    rec = next((e for e in ev if e["event"] == "case_file"), None)
    cf = dbmod.build_case_file(c, dbmod.DB())
    want = (len(cf.candidates), len(cf.scopes), len(cf.comparisons), len(cf.model_dump_json()))
    s3 = next((e["text"] for e in ev if e["event"] == "user_message" and e.get("step") == "S3"), None)
    interp = next((e["value"] for e in ev if e["event"] == "interpretation" and e.get("accepted")), None)
    stated = {v["ad_id"]: v["usd"] for v in (interp or {}).get("stated_values", [])}
    if stated:                                   # run.py applies S2's stated values before S3 (net_value cases)
        cf = dbmod.apply_stated_values(cf, stated)
    prompt_ok = None
    if s3 and HEAD in s3:
        got = json.loads(s3.split(HEAD, 1)[1].split("\n\n# Campaign brief", 1)[0])
        prompt_ok = got == json.loads(json.dumps(cf.model_dump(mode="json", exclude={"brief": {"text"},
                                                                                     "reason_texts": True})))
    cfcheck[c] = {"recorded": rec and (rec["candidates"], rec["scopes"], rec["comparisons"], rec["chars"]),
                  "rebuilt": want, "counts_and_length_match": bool(rec) and
                  (rec["candidates"], rec["scopes"], rec["comparisons"], rec["chars"]) == want,
                  "s3_prompt_case_file_identical": prompt_ok}
out["case_files"] = cfcheck

# 2. case_54
ev54 = events(RD / "traces" / "case_54.jsonl")
p54 = run.plan("case_54")
ctx54 = dbmod.build_context(dbmod.build_case_file("case_54", dbmod.DB()), dbmod.DB())
a54 = allocate(ctx54)
out["case_54"] = {
    "interpretation": next((e["value"] for e in ev54 if e["event"] == "interpretation" and e.get("accepted")), None),
    "code_allocation": {f"{a.ad_variant_id}@{a.scope.scope_id}": float(a.allocation_usd) for a in a54.allocations},
    "code_block_choice": getattr(a54, "block_choice", None),
    "plan_allocation": {f"{a.ad_variant_id}@{a.scope.scope_id}": float(a.allocation_usd) for a in p54.allocations},
    "unallocated": p54.unallocated_budget_usd,
    "comparisons": [c.model_dump(mode="json") for c in p54.comparisons],
    "creative_recommendations": len(p54.creative_recommendations),
    "rationale": p54.rationale,
}

# 3. case_50
ev50 = events(RD / "traces" / "case_50.jsonl")
p50 = run.plan("case_50")
i50 = next((e["value"] for e in ev50 if e["event"] == "interpretation" and e.get("accepted")), None)
out["case_50"] = {
    "decision_deadline": run.context("case_50").case_file.request.decision_deadline,
    "s2_test_result_needed_by": i50 and i50.get("test_result_needed_by"),
    "s2_asks": i50 and i50.get("asks"),
    "s2_test_prices": i50 and i50.get("test_prices"),
    "proposed_tests": [{k: c.model_dump(mode="json").get(k) for k in
                        ("status", "estimated_cost_usd", "available_for_test_usd", "fits_budget", "fits_deadline",
                         "decision_rule")} for c in p50.comparisons if c.status == "proposed"],
    "rationale": p50.rationale,
}

# 4. labels, violations, protocol, judge
out["labels"] = {c: run.cases.get(c, {}).get("label") for c in CASES}
out["violations"] = [f'{e["case_id"]} attempt {e["attempt"]}: {"; ".join(e["violations"])}'
                     for e in events(RD / "policy.jsonl") if e.get("violations")]
proto = []
for kind, d in (("case", RD / "traces"), ("judge", RD / "judge" / "traces")):
    for f in sorted(d.glob("*.jsonl")):
        for e in events(f):
            if e["event"] == "judge_retry" or e["event"] == "harness_error" or (
                    e["event"] == "assistant_turn" and (e.get("error") or "unwrapped" in (e.get("text") or ""))):
                proto.append(f'{kind} {f.stem} {e["event"]} {e.get("step", "")} '
                             f'{(e.get("error") or e.get("text") or e.get("reason") or "")[:100]}')
out["protocol_events"] = proto
judge = {}
for x in events(RD / "judge" / "verdicts.jsonl"):
    v = x["verdict"]
    judge[x["case_id"]] = None if v is None else {
        "EvRD": f'{v["evidence"]}/{v["reasoning"]}/{v["decision"]}', "verdict": v["verdict"],
        **({"reasoning_reason": v["reasoning_reason"], "decision_reason": v["decision_reason"]}
           if v["verdict"] != "pass" else {})}
out["judge"] = judge
print(json.dumps(out, indent=1, ensure_ascii=False))
