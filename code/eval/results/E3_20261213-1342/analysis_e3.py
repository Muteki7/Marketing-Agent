"""E3 experimenter analysis (no model calls). Run from the repository root:

  python code/eval/results/E3_20261213-1342/analysis_e3.py

1. evidence recall/precision of the E3 plans, and the missed source IDs by kind
2. the same if code_evidence() (policy.py, used by fallback rows) were merged into each plan
3. code-only citations with candidate deliveries and scopes added (rejected: precision drops)
4. creative-recommendation and comparison counts, generated vs reference, and S2 'asks'
5. reference co-occurrence of creative recommendations and comparisons over all 37 samples
"""
import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))

from db import build_case_file, build_context  # noqa: E402
from eval.rundata import load_run, references  # noqa: E402
from eval.sets import DEV10, LABELLED  # noqa: E402
from policy import allocate, code_evidence  # noqa: E402

RUN = "E3-20261213-1342-r1"
run, refs = load_run(RUN), references()
kind = lambda s: re.sub(r"_\d+$", "", s)  # noqa: E731


def code_ids(c, extra=""):
    cf = build_case_file(c)
    ctx = build_context(cf)
    g = {e.source_id for e in code_evidence(ctx, allocate(ctx))}
    for k in cf.candidates:
        if extra in ("dels", "dels_scopes"):
            g |= set(k.delivery_ids)
        if extra == "dels_scopes":
            g.add(k.scope_id)
    return g


def stats(ids, gen_fn):
    rec, prec, miss = [], [], collections.Counter()
    for c in ids:
        g, r = gen_fn(c), {e.source_id for e in refs[c].evidence_refs}
        rec.append(len(g & r) / len(r))
        prec.append(len(g & r) / len(g) if g else 0.0)
        for s in r - g:
            miss[kind(s)] += 1
    return {"recall": round(sum(rec) / len(rec), 4), "precision": round(sum(prec) / len(prec), 4),
            "missed_by_kind": dict(miss)}


model = lambda c: {e.source_id for e in run.plan(c).evidence_refs}  # noqa: E731
out = {
    "dev10_model_only": stats(DEV10, model),
    "dev10_code_evidence_only": stats(DEV10, code_ids),
    "dev10_model_union_code_evidence": stats(DEV10, lambda c: model(c) | code_ids(c)),
    "all37_code_evidence_only": stats(sorted(LABELLED), code_ids),
    "all37_code_plus_candidate_deliveries": stats(sorted(LABELLED), lambda c: code_ids(c, "dels")),
    "all37_code_plus_deliveries_and_scopes": stats(sorted(LABELLED), lambda c: code_ids(c, "dels_scopes")),
}
asks = {}
for c in DEV10:
    for line in open(ROOT / "code" / "runs" / RUN / "traces" / f"{c}.jsonl", encoding="utf-8"):
        e = json.loads(line)
        if e["event"] == "interpretation" and e.get("accepted"):
            asks[c] = e["value"]["asks"]
out["dev10_counts_gen_vs_ref"] = {
    c: {"creative": [len(run.plan(c).creative_recommendations), len(refs[c].creative_recommendations)],
        "comparisons": [len(run.plan(c).comparisons), len(refs[c].comparisons)], "s2_asks": asks.get(c)}
    for c in DEV10}
co = collections.Counter(f"creative={bool(p.creative_recommendations)},comparison={bool(p.comparisons)}"
                         for p in refs.values())
out["all37_reference_cooccurrence"] = dict(co)
print(json.dumps(out, indent=1))
