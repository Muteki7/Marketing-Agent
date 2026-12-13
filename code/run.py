"""Batch runner: request CSV -> output.csv, traces, usage report (build_approach §3, §8, §11).

  python code/run.py --set scored                    # the full run (default backend api) -> ./output.csv
  python code/run.py --backend cli --cases case_01,case_12
  python code/run.py --usage-report <run_id>         # rebuild evaluation/usage_report.md from a run

Each case: S1 build_case_file -> S2 interpret (G2) -> S3 plan loop (G3, repair, fallback) -> S4 CSV row.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import threading
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass, asdict
from pathlib import Path

CODE = Path(__file__).resolve().parent
ROOT = CODE.parent
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

from backends import ApiBackend, BackendError, CliBackend, RefusalError, UsageLimitError  # noqa: E402
from db import DATASET, DB, apply_stated_values, build_case_file, build_context, default_db  # noqa: E402
from loop import MAX_TURNS, Recorder, run_interpret, run_plan_step  # noqa: E402
from policy import fallback_row  # noqa: E402
from schema import OUTPUT_COLUMNS  # noqa: E402

# ------------------------------------------------------------------------------------------------
# Settings
# ------------------------------------------------------------------------------------------------
SETTINGS = {
    # User decisions 2026-12-13: only claude-haiku-5-5 (default) or claude-sonnet-5-5, nothing higher. Same model for
    # S2 and S3, and for both backends (§11.1). A case that Haiku refuses is re-run from scratch on Sonnet 5.5.
    "model": "claude-haiku-5-5",
    "escalation_model": "claude-sonnet-5-5",   # None disables escalation
    "max_turns": MAX_TURNS,
    "max_tokens": 16000,
    "effort": None,                     # None = the model's default (medium on Haiku 5.5, high on Sonnet 5.5)
    "server_fallbacks": False,          # off: Haiku 5.5 has none, and Sonnet's "default" routing could pick a model
                                        # above the Sonnet 5.5 ceiling. Refusals escalate client-side instead.
    "version_rule": "strict",           # D7
    "api_concurrency": 12,              # wall time only; the same calls cost the same. 429s are retried by the SDK.
    "cli_concurrency": 3,               # §11.5: 3-4 processes
    "cli_timeout_s": 300,
    "cli_json_schema": True,            # setup check 2026-12-13 (CLI 2.1.346): --json-schema returns structured_output
    "few_shot": 0,                      # E6 variant: number of worked sample plans in the S3 message (0 = off)
    "media_descriptions": False,        # E7 variant: add the cached vision descriptions (code/media_pass.py) to S3
}
# Few-shot examples come only from the dev split (eval_plan E-D1), so held-out answers never reach the model.
# Must equal eval/sets.py DEV25 (checked by a test).
FEW_SHOT_POOL = ["case_01", "case_03", "case_06", "case_11", "case_12", "case_13", "case_16", "case_24", "case_30",
                 "case_636", "case_02", "case_05", "case_07", "case_08", "case_09", "case_14", "case_15", "case_17",
                 "case_19", "case_20", "case_21", "case_23", "case_25", "case_31", "case_35"]
# USD per million tokens (claude-api skill pricing table, cached 2026-11-03). Cache writes (5-minute TTL) are
# priced at 1.25x input and cache reads at 0.1x input. Haiku 5.5 prices are for prompts up to 100K tokens.
# A turn served by any other model (e.g. a server-side refusal fallback) shows as "n/a" cost in the report.
PRICES = {
    "claude-haiku-5-5":  {"input": 0.10, "output": 0.50, "cache_read": 0.01, "cache_write": 0.125},
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00, "cache_read": 0.10, "cache_write": 2.50},
}
REQUEST_SETS = {"scored": "marketing_requests.csv", "sample": "sample_marketing_requests.csv"}


ALLOWED_MODELS = ("claude-haiku-5-5", "claude-sonnet-5-5")     # user decision 2026-12-13


def make_backend(name: str, model: str):
    if model not in ALLOWED_MODELS:
        raise ValueError(f"model {model!r} is not allowed; choose one of {ALLOWED_MODELS}")
    if name == "api":
        return ApiBackend(model=model, max_tokens=SETTINGS["max_tokens"], effort=SETTINGS["effort"],
                          server_fallbacks=SETTINGS["server_fallbacks"])
    if name == "cli":
        return CliBackend(model=model, timeout=SETTINGS["cli_timeout_s"], use_json_schema=SETTINGS["cli_json_schema"])
    raise ValueError(name)


# ------------------------------------------------------------------------------------------------
# Few-shot examples (E6 variant; off unless SETTINGS["few_shot"] > 0)
# ------------------------------------------------------------------------------------------------

def few_shot_examples(case_id: str, k: int, db: DB) -> list[str]:
    """The k nearest dev-split sample plans by objective, then success_event; never the case itself."""
    if k <= 0:
        return []
    req = db.requests[case_id]
    with open(DATASET / "sample_output.csv", encoding="utf-8", newline="") as fh:
        plans = {r["case_id"]: r for r in csv.DictReader(fh)}
    pool = [c for c in FEW_SHOT_POOL if c != case_id]
    score = lambda c: 2 * (db.requests[c].objective == req.objective) + (db.requests[c].success_event == req.success_event)  # noqa: E731
    out = []
    for c in sorted(pool, key=lambda c: (-score(c), c))[:k]:
        row = plans[c]
        body = {col: (row[col] if col == "rationale" else json.loads(row[col])) for col in OUTPUT_COLUMNS[1:]}
        out.append(f"## Example {c} ({db.requests[c].objective})\nQuestion: {db.requests[c].question}\n"
                   f"Worked plan: {json.dumps(body, ensure_ascii=False, separators=(',', ':'))}")
    return out


def media_notes(cf) -> str | None:
    """The cached vision descriptions of this case's ads (see media_pass.py); None if none are cached."""
    from media_pass import media_section
    return media_section({a.ad_id: [f.path for f in a.media] for a in cf.ads if a.media})


# ------------------------------------------------------------------------------------------------
# One case
# ------------------------------------------------------------------------------------------------

@dataclass
class CaseResult:
    case_id: str
    row: dict
    label: str
    interpret_label: str
    turns: int = 0
    tool_calls: int = 0
    violations_first_submit: int | None = None
    reason: str = ""
    seconds: float = 0.0
    model: str = ""
    escalated: bool = False


def run_case(case_id: str, backend, recorder: Recorder, db: DB | None = None, escalation_backend=None) -> CaseResult:
    """One case on `backend`; if the model refuses, the whole case re-runs on `escalation_backend` (Sonnet 5.5)."""
    db = db or default_db()
    rec = recorder.for_case(case_id)
    t0 = time.monotonic()
    try:
        return _run_case_once(case_id, backend, rec, db)
    except RefusalError as e:
        rec.event("refusal", model=backend.model, detail=str(e))
        if escalation_backend is None or escalation_backend.model == backend.model:
            return _fallback_result(case_id, rec, db, f"model refused: {e}", backend.model, t0,
                                    ctx=getattr(e, "ctx", None))
    rec.event("escalate", from_model=backend.model, to_model=escalation_backend.model)
    try:
        r = _run_case_once(case_id, escalation_backend, rec, db)
    except RefusalError as e:
        rec.event("refusal", model=escalation_backend.model, detail=str(e))
        return _fallback_result(case_id, rec, db, f"refused by {backend.model} and {escalation_backend.model}",
                                escalation_backend.model, t0, escalated=True, ctx=getattr(e, "ctx", None))
    r.escalated = True
    r.seconds = time.monotonic() - t0
    return r


def _fallback_result(case_id, rec, db, reason, model, t0, escalated=False, ctx=None) -> CaseResult:
    ctx = ctx or build_context(build_case_file(case_id, db), db)
    rec.event("fallback", reason=reason)
    return CaseResult(case_id, fallback_row(ctx, reason).to_csv_row(case_id), "fallback", "n/a", reason=reason,
                      seconds=time.monotonic() - t0, model=model, escalated=escalated)


def _run_case_once(case_id: str, backend, rec, db: DB) -> CaseResult:
    t0 = time.monotonic()
    cf = build_case_file(case_id, db)                                         # S1
    ctx = build_context(cf, db)
    rec.event("case_file", candidates=len(cf.candidates), scopes=len(cf.scopes), comparisons=len(cf.comparisons),
              chars=len(cf.model_dump_json()))
    try:
        s2 = run_interpret(backend, ctx, rec)                                 # S2 + G2
        stated = {v.ad_id: v.usd for v in s2.interpretation.stated_values}
        if stated:
            cf = apply_stated_values(cf, stated)
        ctx = build_context(cf, db, interpretation=s2.interpretation)
        s3 = run_plan_step(backend, ctx, rec, max_turns=SETTINGS["max_turns"],   # S3 + G3
                           examples=few_shot_examples(case_id, SETTINGS["few_shot"], db),
                           media=media_notes(cf) if SETTINGS["media_descriptions"] else None)
    except UsageLimitError:
        raise
    except RefusalError as e:
        e.ctx = ctx                       # keeps S2's interpretation (and stated values) for a fallback row
        raise
    except BackendError as e:
        rec.event("fallback", reason=f"backend error: {e}")
        plan = fallback_row(ctx, f"model call failed: {e}")
        return CaseResult(case_id, plan.to_csv_row(case_id), "fallback", "n/a", reason=f"backend error: {e}",
                          seconds=time.monotonic() - t0, model=backend.model)
    row = s3.plan.to_csv_row(case_id)                                          # S4
    rec.event("case_done", label=s3.label, reason=s3.reason, turns=s3.turns, interpret=s2.label)
    return CaseResult(case_id, row, s3.label, s2.label, s3.turns, s3.tool_calls, s3.violations_first_submit,
                      s3.reason, time.monotonic() - t0, model=backend.model)


# ------------------------------------------------------------------------------------------------
# Batch
# ------------------------------------------------------------------------------------------------

def request_ids(set_name: str) -> list[str]:
    with open(DATASET / REQUEST_SETS[set_name], encoding="utf-8", newline="") as fh:
        return [r["case_id"] for r in csv.DictReader(fh)]


def write_output(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=OUTPUT_COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


@dataclass
class BatchResult:
    run_id: str
    results: list[CaseResult]
    stopped_by_usage_limit: bool


def run_batch(case_ids: list[str], backend_name: str, model: str, run_id: str | None = None,
              out_path: Path | None = None, concurrency: int | None = None, backend=None,
              extra_config: dict | None = None, escalation_backend=None) -> BatchResult:
    """backend: an already-built backend (tests pass a scripted fake); default make_backend(backend_name, model)."""
    run_id = run_id or time.strftime("%Y%m%d-%H%M%S") + f"-{backend_name}"
    run_dir = CODE / "runs" / run_id
    recorder = Recorder(run_dir, run_id, backend_name)
    injected = backend is not None
    backend = backend or make_backend(backend_name, model)
    esc_model = SETTINGS.get("escalation_model")
    escalation = escalation_backend                 # tests inject both; otherwise built here
    if escalation is None and not injected and esc_model and esc_model != backend.model:
        escalation = make_backend(backend_name, esc_model)
    conc = concurrency or SETTINGS[f"{backend_name}_concurrency"]
    (run_dir / "config.json").write_text(json.dumps({
        "run_id": run_id, "backend": backend_name, "model": model, "settings": SETTINGS, "cases": case_ids,
        "started": time.strftime("%Y-%m-%dT%H:%M:%S%z"), **(extra_config or {})}, indent=1), encoding="utf-8")
    results: dict[str, CaseResult] = {}
    stop = threading.Event()

    def one(cid: str):
        if stop.is_set():
            return None
        try:
            return run_case(cid, backend, recorder, None, escalation)     # the worker thread's own DB
        except UsageLimitError as e:
            stop.set()
            print(f"STOP: usage limit reached ({e}); no further cases start.", file=sys.stderr)
            return None
        except Exception as e:                    # a harness bug: record it, write the safe row, keep going
            recorder.for_case(cid).event("harness_error", error=repr(e), traceback=traceback.format_exc())
            ctx = build_context(build_case_file(cid))
            return CaseResult(cid, fallback_row(ctx, "harness error").to_csv_row(cid), "fallback", "n/a",
                              reason=f"harness error: {e!r}")

    with ThreadPoolExecutor(max_workers=conc) as pool:
        futs = {pool.submit(one, cid): cid for cid in case_ids}
        for f in as_completed(futs):
            r = f.result()
            if r is None:
                continue
            results[r.case_id] = r
            with open(run_dir / "cases.jsonl", "a", encoding="utf-8", newline="\n") as fh:
                fh.write(json.dumps({k: v for k, v in asdict(r).items() if k != "row"}) + "\n")
            print(f"{r.case_id}: {r.label} (S2 {r.interpret_label}, {r.turns} turns, {r.seconds:.0f}s"
                  + (f", escalated to {r.model}" if r.escalated else "") + ")"
                  + (f" - {r.reason}" if r.reason else ""), flush=True)
    ordered = [results[c] for c in case_ids if c in results]
    write_output([r.row for r in ordered], out_path or (run_dir / "output.csv"))
    if out_path:                                   # keep a copy beside the traces for scoring and verdicts
        write_output([r.row for r in ordered], run_dir / "output.csv")
    return BatchResult(run_id, ordered, stop.is_set())


# ------------------------------------------------------------------------------------------------
# Usage report (§8): only backend=api lines of the run that produced output.csv
# ------------------------------------------------------------------------------------------------

def _cost(model: str, u: dict) -> float | None:
    p = PRICES.get(model)
    if not p:
        return None
    return (u["input_tokens"] * p["input"] + u["output_tokens"] * p["output"]
            + u["cache_read_input_tokens"] * p["cache_read"] + u["cache_creation_input_tokens"] * p["cache_write"]) / 1e6


USAGE_KEYS = ["input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"]


def _read_api_usage(path: Path) -> list[dict]:
    if not path.exists():
        return []
    lines = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
    return [x for x in lines if x.get("backend") == "api"]


def _usage_section(title: str, api: list[dict], n: int) -> tuple[list[str], float, set[str]]:
    keys = USAGE_KEYS
    per: dict[str, dict] = {}
    for x in api:
        m = per.setdefault(x["model"] or "unknown", {"calls": 0, **{k: 0 for k in keys}})
        m["calls"] += 1
        for k in keys:
            m[k] += x.get(k) or 0
    tot = {"calls": sum(m["calls"] for m in per.values()), **{k: sum(m[k] for m in per.values()) for k in keys}}
    costs = {mdl: _cost(mdl, m) for mdl, m in per.items()}
    total_cost = sum(c for c in costs.values() if c is not None)
    all_tokens = lambda m: sum(m[k] for k in keys)  # noqa: E731
    out = [f"## {title}", "", f"- Requests: {n}", f"- Model calls: {tot['calls']}", "",
           "| Model | Calls | Input | Output | Cache write | Cache read | Total tokens | Est. cost (USD) |",
           "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for mdl, m in sorted(per.items()):
        c = costs[mdl]
        out.append(f"| {mdl} | {m['calls']} | {m['input_tokens']:,} | {m['output_tokens']:,} | "
                   f"{m['cache_creation_input_tokens']:,} | {m['cache_read_input_tokens']:,} | {all_tokens(m):,} | "
                   f"{'n/a' if c is None else f'{c:.4f}'} |")
    out.append(f"| **All models** | {tot['calls']} | {tot['input_tokens']:,} | {tot['output_tokens']:,} | "
               f"{tot['cache_creation_input_tokens']:,} | {tot['cache_read_input_tokens']:,} | {all_tokens(tot):,} | "
               f"{total_cost:.4f} |")
    out += ["", f"- Total tokens: {all_tokens(tot):,}; average per request: {all_tokens(tot) / n:,.0f}",
            f"- Estimated total cost: ${total_cost:.4f}; per request: ${total_cost / n:.4f}"]
    if any(c is None for c in costs.values()):
        out.append("- Some calls were served by a model without a price in the settings table (cost shown as n/a).")
    return out, total_cost, set(per)


def usage_report(run_id: str, out_path: Path | None = None, n_requests: int | None = None,
                 judge_dir: Path | None = None, include_vision: bool | None = None) -> Path:
    """Generation section from the run's usage.jsonl (backend=api only); judge section from judge_dir/usage.jsonl."""
    run_dir = CODE / "runs" / run_id
    api = _read_api_usage(run_dir / "usage.jsonl")
    if not api:
        raise SystemExit(f"run {run_id} has no backend=api usage lines; the report is built only from an API run")
    cfg = json.loads((run_dir / "config.json").read_text(encoding="utf-8"))
    n = n_requests or len(cfg["cases"])
    gen, gen_cost, models = _usage_section("Generation (S2 interpret + S3 plan)", api, n)
    if include_vision is None:                      # the vision pass counts when the run used its descriptions
        include_vision = bool(cfg.get("settings", {}).get("media_descriptions"))
    out = [f"# Token usage and cost: run `{run_id}`", "",
           "- Provider: Anthropic (Claude API, `anthropic` Python SDK). Backend: api.", ""] + gen
    parts = [("generation", gen_cost)]
    vision = _read_api_usage(CODE / "media_cache" / "usage.jsonl") if include_vision else []
    if vision:
        vsec, v_cost, v_models = _usage_section("Vision pre-pass (one-time, cached; media_pass.py; files, not requests)",
                                                vision, len({x["case_id"] for x in vision}))
        out += [""] + vsec
        models |= v_models
        parts.append(("vision pre-pass", v_cost))
    judge = _read_api_usage(judge_dir / "usage.jsonl") if judge_dir else []
    if judge:
        jsec, j_cost, j_models = _usage_section("Evaluation judge (T2 slice, reported separately)", judge,
                                                len({x["case_id"] for x in judge}))
        out += [""] + jsec
        models |= j_models
        parts.append(("judge", j_cost))
    if len(parts) > 1:
        out += ["", "## Overall", "", "- Estimated cost, " + " + ".join(n for n, _ in parts)
                + f": ${sum(c for _, c in parts):.4f}"]
    out += ["", "Prices (USD per million tokens): " + "; ".join(
                f"{k}: in {v['input']}, out {v['output']}, cache read {v['cache_read']}, cache write {v['cache_write']}"
                for k, v in PRICES.items() if k in models) + ".",
            "Costs are estimates from token counts and list prices, not invoices."]
    path = out_path or (ROOT / "evaluation" / "usage_report.md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--backend", choices=["api", "cli"], default="api")
    ap.add_argument("--model", default=SETTINGS["model"], choices=ALLOWED_MODELS)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--cases", help="comma-separated case IDs")
    g.add_argument("--set", choices=list(REQUEST_SETS), help="every request in the scored or sample file")
    ap.add_argument("--out", type=Path, help="output CSV path (default: ./output.csv for --set scored, "
                                             "else code/runs/<run_id>/output.csv)")
    ap.add_argument("--concurrency", type=int)
    ap.add_argument("--run-id")
    ap.add_argument("--usage-report", metavar="RUN_ID", help="only rebuild the usage report of a finished run")
    a = ap.parse_args(argv)
    if a.usage_report:
        jd = CODE / "runs" / a.usage_report / "judge"
        print(usage_report(a.usage_report, judge_dir=jd if (jd / "usage.jsonl").exists() else None))
        return
    if not (a.cases or a.set):
        ap.error("give --cases or --set")
    ids = [c.strip() for c in a.cases.split(",")] if a.cases else request_ids(a.set)
    out = a.out or (ROOT / "output.csv" if a.set == "scored" else None)
    batch = run_batch(ids, a.backend, a.model, a.run_id, out, a.concurrency)
    labels = {}
    for r in batch.results:
        labels[r.label] = labels.get(r.label, 0) + 1
    print(f"run {batch.run_id}: {len(batch.results)}/{len(ids)} cases written; labels {labels}"
          + ("; STOPPED by a usage limit" if batch.stopped_by_usage_limit else ""))
    if a.backend == "api" and a.set == "scored" and not batch.stopped_by_usage_limit:
        print(usage_report(batch.run_id, n_requests=len(ids)))


if __name__ == "__main__":
    main()
