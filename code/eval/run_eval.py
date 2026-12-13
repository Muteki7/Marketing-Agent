"""Experiment driver (eval_plan.md §6-§8). Run from the repository root:

  python code/eval/run_eval.py --exp E0                                    # T0 invariants (unit tests, no model)
  python code/eval/run_eval.py --exp E1 --cases dev25                      # offline allocation rules
  python code/eval/run_eval.py --exp E2                                    # offline tolerance and rounding
  python code/eval/run_eval.py --exp E3 --backend cli --cases dev10
  python code/eval/run_eval.py --exp E4 --backend cli --cases dev10 --repeats 3
  python code/eval/run_eval.py --exp E5 --backend cli --cases probe8
  python code/eval/run_eval.py --exp E6 --backend cli --cases dev10 --repeats 2 --variant few_shot=2 --baseline <E4 dir>
  python code/eval/run_eval.py --exp E9 --backend api --cases api3 --baseline <E4 dir> --confirm-api

Safeguards:
  * a configuration snapshot and run IDs are written before anything starts
  * CLI batches larger than CLI_BATCH_CAP case-runs are refused (E-D4; the user raises the cap from 15 to 30)
  * a usage-limit message stops the batch (and every later repeat)
  * --backend api is refused without --confirm-api (every API run needs the user's go-ahead)
Results go to code/eval/results/<ID>_<YYYYMMDD-HHMM>/: config.json, metrics.json, summary.md (§7).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import statistics
import subprocess
import sys
import time
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
ROOT = CODE.parent
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

import run as runmod  # noqa: E402
from eval import judge as judgemod  # noqa: E402
from eval.rundata import load_run  # noqa: E402
from eval.score_t1 import REFERENCE_METRICS, INVARIANT_METRICS, score_run  # noqa: E402
from eval.sets import resolve  # noqa: E402

CLI_BATCH_CAP = 30            # E-D4: raised from 15 on 2026-12-13 after E3; the user confirmed the session limit held.
RESULTS = CODE / "eval" / "results"
EXPERIMENTS = {"E0", "E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8", "E9", "E10", "E11", "E12"}
API_EXPERIMENTS = {"E9", "E10", "E11", "E12"}
VARIANTS = {"few_shot": int, "max_turns": int, "effort": str, "media": str}
JUDGE_KEYS = ["judge_evidence", "judge_reasoning", "judge_decision"]
E7_FOCUS = ["case_01", "case_30", "case_34"]
COMPARE_METRICS = ["pair_f1", "amount_err", "unalloc_err", "metric_agree", "evidence_recall", "comparison_agree",
                   "violations_first_submit", "harness_errors", "cli_parse_failures"]


class Refused(SystemExit):
    pass


# ------------------------------------------------------------------------------------------------
# Guards
# ------------------------------------------------------------------------------------------------

def check_guards(exp: str, backend: str | None, n_case_runs: int, n_judge: int, confirm_api: bool,
                 cap: int = CLI_BATCH_CAP) -> None:
    if exp not in EXPERIMENTS:
        raise Refused(f"unknown experiment {exp}")
    if backend == "api" and not confirm_api:
        raise Refused("Refusing: --backend api spends API credits. Re-run with --confirm-api after the user's go-ahead.")
    if exp in API_EXPERIMENTS and backend != "api":
        raise Refused(f"{exp} is an API experiment: use --backend api --confirm-api.")
    if backend == "cli" and n_case_runs > cap:
        raise Refused(f"Refusing: {n_case_runs} case-runs exceed the CLI batch cap of {cap} (E-D4).")
    if backend == "cli" and n_judge > cap:
        raise Refused(f"Refusing: {n_judge} judge calls exceed the CLI batch cap of {cap} (E-D4).")


def parse_variants(items: list[str]) -> dict:
    out = {}
    for it in items:
        k, _, v = it.partition("=")
        if k == "media":
            if v not in ("descriptions", "off"):
                raise Refused("media variant: use media=descriptions or media=off")
            if v == "descriptions" and not (CODE / "media_cache" / "descriptions.json").exists():
                raise Refused("media=descriptions needs the vision cache: run code/media_pass.py first.")
            out["media_descriptions"] = v == "descriptions"
            continue
        if k not in VARIANTS:
            raise Refused(f"unknown variant {k!r}; known: {', '.join(VARIANTS)}")
        if k == "few_shot" and v in ("on", "off"):
            v = "2" if v == "on" else "0"
        out[k] = VARIANTS[k](v)
    return out


# ------------------------------------------------------------------------------------------------
# Snapshot and aggregation
# ------------------------------------------------------------------------------------------------

def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()[:12] if p.exists() else "missing"


def snapshot(exp: str, args: dict, run_ids: list[str], variants: dict) -> dict:
    try:
        commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                                timeout=10).stdout.strip()
        dirty = bool(subprocess.run(["git", "status", "--porcelain", "code"], cwd=ROOT, capture_output=True,
                                    text=True, timeout=10).stdout.strip())
    except (OSError, subprocess.TimeoutExpired):
        commit, dirty = "unknown", None
    return {"experiment": exp, "created": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "args": args, "run_ids": run_ids,
            "variants": variants, "settings": dict(runmod.SETTINGS), "cli_batch_cap": CLI_BATCH_CAP,
            "git_commit": commit, "code_dirty": dirty,
            "prompt_sha256_12": {p: _sha(CODE / p) for p in ("prompts/interpret.md", "prompts/plan.md",
                                                             "eval/prompts/judge.md")}}


def across_repeats(scores: list[dict]) -> dict:
    """Mean and range over repeats of each repeat-level mean, plus per-case ranges (the spread for §4.3)."""
    out: dict = {"repeats": len(scores), "metrics": {}, "per_case": {}}
    for s in scores:                                    # judge scores, when the run was judged
        for k in JUDGE_KEYS:
            vals = [v[k] for v in s["per_case"].values() if v.get(k) is not None]
            if vals:
                s["summary"][k] = round(statistics.fmean(vals), 4)
    for k in COMPARE_METRICS + JUDGE_KEYS + [m for m in INVARIANT_METRICS if m not in COMPARE_METRICS]:
        vals = [s["summary"].get(k) for s in scores if s["summary"].get(k) is not None]
        if vals:
            out["metrics"][k] = {"mean": round(statistics.fmean(vals), 4), "min": min(vals), "max": max(vals),
                                 "spread": round(max(vals) - min(vals), 4)}
    cases = sorted({c for s in scores for c in s["per_case"]})
    for c in cases:
        row = {}
        for k in REFERENCE_METRICS + ["violations_first_submit", "harness_errors"] + JUDGE_KEYS:
            vals = [s["per_case"][c].get(k) for s in scores if c in s["per_case"]]
            vals = [v for v in vals if isinstance(v, (int, float)) and not isinstance(v, bool)]
            if vals:
                row[k] = {"mean": round(statistics.fmean(vals), 4), "min": min(vals), "max": max(vals)}
        row["labels"] = [s["per_case"][c]["outcome_label"] for s in scores if c in s["per_case"]]
        row["value_source_ok"] = [s["per_case"][c].get("value_source_ok") for s in scores if c in s["per_case"]]
        out["per_case"][c] = row
    return out


# ------------------------------------------------------------------------------------------------
# Pre-registered rules (eval_plan §6). Thresholds are fixed here; do not edit them after seeing results.
# ------------------------------------------------------------------------------------------------

def _m(agg: dict, k: str, stat: str = "mean"):
    return agg["metrics"].get(k, {}).get(stat)


def rule_e3(scores: list[dict], agg: dict) -> tuple[str, list[str]]:
    notes, ok = [], True
    for s in scores:
        sm = s["summary"]
        if (sm.get("harness_errors") or 0) > 0:
            ok = False
            notes.append(f"{s['run_id']}: harness_errors > 0")
        if sm["rows_valid"] != sm["cases"]:
            ok = False
            notes.append(f"{s['run_id']}: {sm['cases'] - sm['rows_valid']} cases without a valid row")
        if sm["harness_fallbacks"]:
            ok = False
            notes.append(f"{s['run_id']}: {sm['harness_fallbacks']} fallbacks caused by the harness")
        if (sm.get("cli_parse_failures") or 0) > 1:
            ok = False
            notes.append(f"{s['run_id']}: CLI parse failures {sm['cli_parse_failures']} per case > 1")
    notes.append("Information only: labels " + json.dumps([s["summary"]["outcome_labels"] for s in scores])
                 + f"; pair_f1 {_m(agg, 'pair_f1')}")
    notes.append("STOP: the user confirms the session limit held before any 30-run batch.")
    return ("pass" if ok else "fail"), notes


def rule_e5(scores: list[dict], run_ids: list[str]) -> tuple[str, list[str]]:
    run = load_run(run_ids[0])
    per = scores[0]["per_case"]
    checks: dict[str, str] = {}
    for c in ("case_59", "case_145", "case_36", "case_44"):
        v = per.get(c, {}).get("value_source_ok")
        checks[f"value_source_ok {c}"] = "pass" if v else "fail"
    # case_219: the case file pools eligible deliveries only, and no list in the plan's ab-test_219 entry
    cf = run.context("case_219").case_file
    comp = next((x for x in cf.comparisons if x.comparison_id == "ab-test_219"), None)
    code_ok = comp is not None and all("delivery_541" not in a.delivery_ids for a in comp.arms)
    plan = run.plan("case_219")
    lists_ok = True
    if plan:
        for entry in plan.comparisons:
            if entry.comparison_id == "ab-test_219":
                d = entry.model_dump(mode="json")
                lists_ok = not any(isinstance(v, list) and "delivery_541" in v for v in d.values())
    checks["case_219 pools eligible deliveries only"] = "pass" if (code_ok and lists_ok and plan) else "fail"
    # case_38: scope_329 bookable, room from the brief (D10); a funded scope_329 pair cites the brief
    ctx = run.context("case_38")
    s = ctx.case_file.scope("scope_329")
    plan = run.plan("case_38")
    funded = plan and any(a.scope.scope_id == "scope_329" for a in plan.allocations)
    cites_brief = plan and any(e.source_id == ctx.campaign_id for e in plan.evidence_refs)
    proven_there = any(c.proven for c in ctx.case_file.candidates if c.scope_id == "scope_329")
    if not (s and s.status == "open" and "D10" in (s.room_source or "")) or plan is None:
        checks["case_38 scope_329 bookable, cited to the brief"] = "fail"
    elif funded:
        checks["case_38 scope_329 bookable, cited to the brief"] = "pass" if cites_brief else "fail"
    else:
        checks["case_38 scope_329 bookable, cited to the brief"] = \
            "pass" if not proven_there else "manual: a proven scope_329 pair was left unfunded"
    # case_50: ad_01@scope_287 uses ad-limit_10 ($47), never ad-limit_11
    plan = run.plan("case_50")
    ok = plan is not None and not any(e.source_id == "ad-limit_11" for e in plan.evidence_refs)
    for a in (plan.allocations if plan else []):
        if (a.ad_variant_id, a.scope.scope_id) == ("ad_01", "scope_287"):
            ok = ok and float(a.allocation_usd) <= 47 and any(e.source_id == "ad-limit_10" for e in plan.evidence_refs)
    checks["case_50 uses ad-limit_10"] = "pass" if ok else "fail"
    status = "pass" if all(v == "pass" for v in checks.values()) else \
        ("fail" if any(v == "fail" for v in checks.values()) else "manual")
    return status, [f"{k}: {v}" for k, v in checks.items()] + ["Any failure is a build bug: report it to the builder."]


def load_baseline(path: str | None) -> dict | None:
    if not path:
        return None
    p = Path(path)
    p = p / "metrics.json" if p.is_dir() else p
    return json.loads(p.read_text(encoding="utf-8"))["across_repeats"]


def rule_vs_baseline(exp: str, agg: dict, base: dict | None) -> tuple[str, list[str]]:
    if base is None:
        return "needs --baseline", ["Give --baseline <E4 results dir> to apply the pre-registered rule."]
    notes = []

    def beats(k, higher_better=True):
        m, b, spread = _m(agg, k), _m(base, k), _m(base, k, "spread") or 0.0
        if m is None or b is None:
            return None
        diff = (m - b) if higher_better else (b - m)
        notes.append(f"{k}: {m} vs baseline {b} (baseline spread {spread})")
        return diff > spread

    # E6, E8 and E9 rules rewritten 2026-12-13 before any of them ran (eval_plan S-13): with code computing the
    # allocation (S-7) and exact metric copies (S-8), pair_f1, amount_err and metric_agree are always 1.0 on the
    # labelled sets, so the rules now use the metrics that still measure the model.
    if exp == "E6":
        better = [beats("evidence_recall"), beats("judge_reasoning")]
        vfs, vfs_b = _m(agg, "violations_first_submit"), _m(base, "violations_first_submit")
        worse = vfs is not None and vfs_b is not None and vfs > vfs_b
        notes.append(f"violations_first_submit: {vfs} vs baseline {vfs_b}")
        if all(b is None for b in better):
            return "needs metrics", notes + ["no evidence_recall or judge_reasoning in this run or the baseline"]
        return ("adopt" if any(better) and not worse else "do not adopt (tie or worse)"), notes
    if exp == "E8":
        drops, seen = [], 0
        for k in ("evidence_recall", "comparison_agree", "judge_reasoning"):
            m, b, spread = _m(agg, k), _m(base, k), _m(base, k, "spread") or 0.0
            if m is not None and b is not None:
                seen += 1
                notes.append(f"{k}: held-out {m} vs dev10 {b} (spread {spread})")
                if b - m > spread:
                    drops.append(k)
        if not seen:
            return "needs metrics", notes
        return ("fail: clear drop (overfitting), do not adopt" if drops else "pass"), notes
    if exp == "E9":
        ok = (_m(agg, "harness_errors") or 0) == 0
        labels = [lab for row in agg["per_case"].values() for lab in row.get("labels", [])]
        if "fallback" in labels:
            ok = False
            notes.append(f"fallback labels on the API: {labels}")
        for c, row in agg["per_case"].items():
            for k in ("evidence_recall", "comparison_agree"):
                bc, g = base["per_case"].get(c, {}).get(k), row.get(k)
                if bc and g:
                    # across_repeats rounds means to 4 decimals; E4's min/max are unrounded (E9 finding)
                    inside = bc["min"] - 5e-5 <= g["mean"] <= bc["max"] + 5e-5
                    notes.append(f"{c}: api {k} {g['mean']} vs cli range [{bc['min']}, {bc['max']}]"
                                 + ("" if inside else "  <- outside"))
                    ok = ok and inside
        return ("pass" if ok else "fail: report the gap before going on"), notes
    if exp == "E7":
        # adopt only if the T2 Reasoning score rises on case_01, case_30 and case_34 without a drop on the others
        def jr(agg_, c):
            return agg_["per_case"].get(c, {}).get("judge_reasoning", {}).get("mean")
        missing = [c for c in agg["per_case"] if jr(agg, c) is None or jr(base, c) is None]
        if missing:
            return "needs judge scores", [f"no judge reasoning score for {', '.join(missing)} in this run or the "
                                          "baseline: run both with --judge"]
        rises = all(jr(agg, c) > jr(base, c) for c in E7_FOCUS if c in agg["per_case"])
        drops = [c for c in agg["per_case"] if c not in E7_FOCUS and jr(agg, c) < jr(base, c)]
        notes += [f"{c}: reasoning {jr(agg, c)} vs baseline {jr(base, c)}" for c in agg["per_case"]]
        return ("adopt" if rises and not drops else "do not adopt"), notes
    return "n/a", notes


def cost_projection(run_ids: list[str], n_target: int = 500) -> list[str]:
    calls = toks_in = toks_out = 0
    cost = 0.0
    cases = set()
    for rid in run_ids:
        for path in [runmod.CODE / "runs" / rid / "usage.jsonl"]:
            for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
                x = json.loads(line)
                if x.get("backend") != "api":
                    continue
                cases.add(x["case_id"])
                calls += 1
                u = {k: x.get(k) or 0 for k in runmod.USAGE_KEYS}
                toks_in += u["input_tokens"] + u["cache_read_input_tokens"] + u["cache_creation_input_tokens"]
                toks_out += u["output_tokens"]
                cost += runmod._cost(x["model"], u) or 0.0
    if not cases:
        return ["no api usage recorded"]
    k = n_target / len(cases)
    return [f"{len(cases)} cases, {calls} calls, {toks_in:,} input and {toks_out:,} output tokens, est. ${cost:.4f}",
            f"Projected for {n_target} requests: ~{int(calls * k):,} calls, ~{int(toks_in * k):,} input and "
            f"~{int(toks_out * k):,} output tokens, est. ${cost * k:.2f} (the user approves the budget)."]


def judge_step(rid: str, ids: list[str], exp: str, backend, backend_name: str, score: dict) -> bool:
    """Judge one run and attach its scores. Returns True if a usage limit stopped it (E4 finding 6): the verdicts
    written so far are kept, results are still written, and nothing after it runs."""
    from backends import UsageLimitError
    jids = judgemod.final_slice(load_run(rid), ids) if exp == "E12" else ids   # E-D2 slice on the full run
    stopped = False
    try:
        judgemod.judge_run(rid, backend, backend_name, jids)
    except UsageLimitError as e:
        print(f"STOP: usage limit reached while judging ({e}); keeping the verdicts written so far.", file=sys.stderr)
        stopped = True
    for c, j in judgemod.load_verdicts(rid).items():
        v = j.get("verdict")
        if v and c in score["per_case"]:
            score["per_case"][c].update({"judge_evidence": v["evidence"], "judge_reasoning": v["reasoning"],
                                         "judge_decision": v["decision"], "judge_verdict": v["verdict"]})
    return stopped


# ------------------------------------------------------------------------------------------------
# Writing results
# ------------------------------------------------------------------------------------------------

def write_results(exp: str, rdir: Path, cfg: dict, payload: dict, status: str, notes: list[str],
                  recommendation: str) -> Path:
    rdir.mkdir(parents=True, exist_ok=True)
    (rdir / "metrics.json").write_text(json.dumps(payload, indent=1, default=str), encoding="utf-8")
    lines = [f"# {exp} results", "", "## Configuration", "",
             f"- Backend: {cfg['args'].get('backend')}; model: {cfg['args'].get('model')}",
             f"- Cases: {cfg['args'].get('cases')} x {cfg['args'].get('repeats', 1)} repeats",
             f"- Variants: {json.dumps(cfg['variants'])}",
             f"- Prompt hashes: {json.dumps(cfg['prompt_sha256_12'])}",
             f"- Git: {cfg['git_commit']} (code dirty: {cfg['code_dirty']})",
             f"- Runs: {', '.join(cfg['run_ids']) or 'none'} (traces, usage and policy under code/runs/<run_id>/)", ""]
    agg = payload.get("across_repeats")
    if agg:
        lines += ["## Metrics (mean over repeats; range across repeat means)", "",
                  "| Metric | Mean | Min | Max | Spread |", "| --- | ---: | ---: | ---: | ---: |"]
        lines += [f"| {k} | {v['mean']} | {v['min']} | {v['max']} | {v['spread']} |" for k, v in agg["metrics"].items()]
        lines += ["", "## Per case", "", "| Case | pair_f1 | amount_err | metric_agree | evidence_recall | labels |",
                  "| --- | ---: | ---: | ---: | ---: | --- |"]
        for c, row in agg["per_case"].items():
            f = lambda k: (f"{row[k]['mean']:.3f} [{row[k]['min']:.3f}, {row[k]['max']:.3f}]" if k in row else "")  # noqa: E731
            lines.append(f"| {c} | {f('pair_f1')} | {f('amount_err')} | {f('metric_agree')} | "
                         f"{f('evidence_recall')} | {', '.join(row['labels'])} |")
        lines.append("")
    lines += ["## Result against the pre-registered rule", "", f"**{status}**", ""] + [f"- {n}" for n in notes]
    lines += ["", "## Recommended change for the builder", "", recommendation, ""]
    (rdir / "summary.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    return rdir


# ------------------------------------------------------------------------------------------------
# Main
# ------------------------------------------------------------------------------------------------

def run_offline(exp: str, args, rdir: Path, cfg: dict) -> Path:
    if exp == "E0":
        r = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", str(CODE / "tests"), "-t",
                            str(CODE / "tests")], capture_output=True, text=True, cwd=ROOT)
        tail = (r.stderr or r.stdout).strip().splitlines()[-3:]
        return write_results(exp, rdir, cfg, {"returncode": r.returncode, "tail": tail},
                             "pass" if r.returncode == 0 else "fail", tail,
                             "none" if r.returncode == 0 else "fix T0 before any experiment")
    if exp == "E1":
        from eval.offline import allocation_rules as ar
        ids = resolve(args.cases or "dev25")
        res = {n: ar.evaluate(fn, ids) for n, fn in ar.rules([0.1, 0.25, 0.5]).items()}
        order = sorted(res, key=lambda n: (-res[n]["pair_f1"], res[n]["amount_err"], n))
        notes = [f"{n}: pair_f1 {res[n]['pair_f1']}, amount_err {res[n]['amount_err']}, exact "
                 f"{res[n]['exact']}/{res[n]['cases']}" for n in order]
        if len(ids) == 37 and any(res[n]["exact"] == 37 for n in order):
            notes.append("A rule reproduces all 37 reference allocations: STOP and ask the user (revisits D5).")
        return write_results(exp, rdir, cfg, {"rules": res, "order": order}, f"best on {args.cases}: {order[0]}",
                             notes, "experimenter fills in")
    from eval.offline import tolerance
    r = tolerance.sweep()
    return write_results(exp, rdir, cfg, r, f"smallest tolerance accepting 37/37: {r['smallest_tolerance_accepting_all']}",
                         [json.dumps(r["accepted_by_tolerance"]), json.dumps(r["rounding_matches"])],
                         "experimenter fills in")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exp", required=True)
    ap.add_argument("--backend", choices=["api", "cli"])
    ap.add_argument("--model", default=runmod.SETTINGS["model"], choices=runmod.ALLOWED_MODELS)
    ap.add_argument("--cases", help="dev10 | dev25 | holdout12 | probe8 | api3 | samples | scored | comma IDs")
    ap.add_argument("--repeats", type=int, default=1)
    ap.add_argument("--variant", action="append", default=[], help="key=value, e.g. few_shot=2")
    ap.add_argument("--judge", action="store_true", help="also run the T2 judge on every case-run")
    ap.add_argument("--baseline", help="results dir (or metrics.json) of the E4 baseline")
    ap.add_argument("--confirm-api", action="store_true")
    a = ap.parse_args(argv)
    exp = a.exp.upper()
    stamp = time.strftime("%Y%m%d-%H%M")
    rdir = RESULTS / f"{exp}_{stamp}"
    variants = parse_variants(a.variant)

    if exp in ("E0", "E1", "E2"):
        check_guards(exp, None, 0, 0, a.confirm_api)
        cfg = snapshot(exp, vars(a), [], variants)
        rdir.mkdir(parents=True, exist_ok=True)
        (rdir / "config.json").write_text(json.dumps(cfg, indent=1), encoding="utf-8")
        print(run_offline(exp, a, rdir, cfg))
        return
    if exp == "E7" and "media_descriptions" not in variants:
        raise Refused("E7 compares media descriptions on vs off: pass --variant media=descriptions (and a baseline "
                      "run with --judge via --baseline).")
    if not a.backend:
        ap.error("this experiment needs --backend")
    if exp == "E12":
        a.cases = "scored"
    ids = resolve(a.cases or "dev10")
    n_runs = len(ids) * a.repeats
    check_guards(exp, a.backend, n_runs, n_runs if a.judge else 0, a.confirm_api)

    run_ids = [f"{exp}-{stamp}-r{r + 1}" for r in range(a.repeats)]
    runmod.SETTINGS.update(variants)
    cfg = snapshot(exp, vars(a), run_ids, variants)
    rdir.mkdir(parents=True, exist_ok=True)
    (rdir / "config.json").write_text(json.dumps(cfg, indent=1), encoding="utf-8")
    print(f"{exp}: {len(ids)} cases x {a.repeats} repeats on {a.backend}/{a.model}; results -> {rdir}", flush=True)

    scores, stopped = [], False
    for rid in run_ids:
        out = ROOT / "output.csv" if exp == "E12" else None
        batch = runmod.run_batch(ids, a.backend, a.model, run_id=rid, out_path=out,
                                 extra_config={"experiment": exp, "variants": variants})
        scores.append(score_run(rid, ids))
        if a.judge and not batch.stopped_by_usage_limit:
            if judge_step(rid, ids, exp, runmod.make_backend(a.backend, a.model), a.backend, scores[-1]):
                stopped = True
                break
        if batch.stopped_by_usage_limit:
            stopped = True
            break
    agg = across_repeats(scores)
    base = load_baseline(a.baseline)
    if stopped:
        status, notes = "stopped", ["A usage-limit message stopped the batch. Nothing after it ran; do not retry."]
    elif exp == "E3":
        status, notes = rule_e3(scores, agg)
    elif exp == "E4":
        status, notes = "recorded", ["Baseline mean and range recorded; this spread is the bar for later comparisons."]
    elif exp == "E5":
        status, notes = rule_e5(scores, run_ids)
    elif exp in ("E6", "E7", "E8", "E9"):
        status, notes = rule_vs_baseline(exp, agg, base)
    elif exp == "E11":
        status, notes = "projection", cost_projection(run_ids)
    elif exp == "E12":
        from eval.verdicts import write_evaluation
        status = "full run written"
        notes = [str(runmod.usage_report(run_ids[0], n_requests=len(ids),
                                         judge_dir=runmod.CODE / "runs" / run_ids[0] / "judge")),
                 str(write_evaluation(run_ids[0]))]
    else:                                            # E10: held-out on the API; stands in for E8 (S-18)
        s8, n8 = rule_vs_baseline("E8", agg, base)
        status = f"held-out rule (E8's, via S-18): {s8}. The user decides go/no-go for E12"
        notes = n8 + cost_projection(run_ids)
    payload = {"experiment": exp, "scores": scores, "across_repeats": agg}
    print(write_results(exp, rdir, cfg, payload, status, notes, "experimenter fills in"))
    print(f"{exp}: {status}")


if __name__ == "__main__":
    try:
        main()
    except Refused as e:
        print(e, file=sys.stderr)
        sys.exit(2)
