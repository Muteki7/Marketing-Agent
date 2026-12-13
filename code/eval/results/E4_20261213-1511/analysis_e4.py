"""E4 experimenter analysis (no model calls). Run from the repository root:

  python code/eval/results/E4_20261213-1511/analysis_e4.py

Adds what the harness summary leaves out, from metrics.json and code/runs/E4-20261213-1511-r{1,2,3}/:
1. mean and range across repeats of evidence_precision and creative_count_delta (not in across_repeats)
2. per case: creative and comparison counts per repeat vs the reference, and S2 'asks' (S-11 check)
3. judge scores and verdicts per case and repeat, with the reasons for every non-pass
4. protocol events: StructuredOutput unwraps and parse errors by step, in case-runs and judge runs,
   next to the counted cli_parse_failures
5. first-submit violations
6. CLI usage totals (calls and tokens) for case-runs and judge
"""
import collections
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "code"))

from eval.rundata import load_run, references  # noqa: E402
from eval.sets import DEV10  # noqa: E402

RUNS = [f"E4-20261213-1511-r{i}" for i in (1, 2, 3)]
RUNDIR = ROOT / "code" / "runs"
metrics = json.loads((HERE / "metrics.json").read_text(encoding="utf-8"))
refs = references()


def mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 4) if xs else None


def events(path):
    return [json.loads(line) for line in open(path, encoding="utf-8")] if path.exists() else []


out = {}

# 1. metrics missing from across_repeats
extra = {}
for k in ("evidence_precision", "creative_count_delta"):
    per_run = [mean([pc.get(k) for pc in s["per_case"].values()]) for s in metrics["scores"]]
    extra[k] = {"per_run": per_run, "mean": mean(per_run), "min": min(per_run), "max": max(per_run),
                "spread": round(max(per_run) - min(per_run), 4)}
out["metrics_not_in_harness_summary"] = extra

# 2. creative / comparison counts vs reference and S2 asks
counts = {}
for c in DEV10:
    row = {"ref_creative": len(refs[c].creative_recommendations), "ref_comparisons": len(refs[c].comparisons),
           "gen_creative": [], "gen_comparisons": [], "asks": []}
    for rid in RUNS:
        p = load_run(rid).plan(c)
        row["gen_creative"].append(len(p.creative_recommendations) if p else None)
        row["gen_comparisons"].append(len(p.comparisons) if p else None)
        acc = [e for e in events(RUNDIR / rid / "traces" / f"{c}.jsonl")
               if e["event"] == "interpretation" and e.get("accepted")]
        row["asks"].append(acc[-1]["value"]["asks"] if acc else None)
    counts[c] = row
out["creative_and_comparison_counts"] = counts
tot = lambda key: sum(sum(x for x in r[key] if x is not None) for r in counts.values())  # noqa: E731
out["creative_totals"] = {"generated_over_3_repeats": tot("gen_creative"),
                          "reference_x3": 3 * sum(r["ref_creative"] for r in counts.values())}

# 3. judge
judge, nonpass = {}, []
for i, rid in enumerate(RUNS, 1):
    for line in open(RUNDIR / rid / "judge" / "verdicts.jsonl", encoding="utf-8"):
        x = json.loads(line)
        v = x["verdict"]
        judge.setdefault(x["case_id"], []).append(
            None if v is None else f'{v["evidence"]}/{v["reasoning"]}/{v["decision"]} {v["verdict"]}')
        if v is None or v["verdict"] != "pass":
            nonpass.append({"run": f"r{i}", "case": x["case_id"], "verdict": v and v["verdict"],
                            "scores": v and [v["evidence"], v["reasoning"], v["decision"]],
                            "reasoning_reason": v and v["reasoning_reason"],
                            "decision_reason": v and v["decision_reason"]})
out["judge_E_R_D_by_case"] = judge
out["judge_verdict_counts"] = dict(collections.Counter(
    (s.split()[-1] if s else "no verdict") for vs in judge.values() for s in vs))
out["judge_reasoning_mean_by_case"] = {
    c: mean([int(s.split("/")[1]) for s in vs if s]) for c, vs in judge.items()}
out["judge_nonpass"] = nonpass

# 4. protocol events
proto = collections.Counter()
detail = []
for rid in RUNS:
    for kind, d in (("case", RUNDIR / rid / "traces"), ("judge", RUNDIR / rid / "judge" / "traces")):
        for f in sorted(d.glob("*.jsonl")):
            for e in events(f):
                if e["event"] != "assistant_turn":
                    continue
                if "unwrapped a StructuredOutput" in (e.get("text") or ""):
                    proto[f"{kind}:{e['step']}:unwrapped"] += 1
                if e.get("error"):
                    proto[f"{kind}:{e['step']}:parse_error"] += 1
                    detail.append(f"{rid} {kind} {f.stem} {e['step']} turn {e['turn']}: {e['error'][:90]}")
out["protocol_events"] = dict(sorted(proto.items()))
out["parse_error_detail"] = detail
out["counted_cli_parse_failures"] = {
    s["run_id"]: {c: pc["cli_parse_failures"] for c, pc in s["per_case"].items() if pc["cli_parse_failures"]}
    for s in metrics["scores"]}

# 5. first-submit violations
viol = []
for rid in RUNS:
    for e in events(RUNDIR / rid / "policy.jsonl"):
        if e.get("violations"):
            viol.append(f'{rid} {e["case_id"]} attempt {e["attempt"]}: {"; ".join(e["violations"])}')
out["violations"] = viol

# 6. usage
use = collections.Counter()
for rid in RUNS:
    for kind, p in (("case", RUNDIR / rid / "usage.jsonl"), ("judge", RUNDIR / rid / "judge" / "usage.jsonl")):
        for u in events(p):
            use[f"{kind}_calls"] += 1
            for k in ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"):
                use[f"{kind}_{k}"] += u.get(k) or 0
out["usage"] = dict(use)

print(json.dumps(out, indent=1, ensure_ascii=False))
