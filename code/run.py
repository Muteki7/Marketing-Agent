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

from backends import ApiBackend, BackendError, CliBackend, UsageLimitError  # noqa: E402
from db import DB, apply_stated_values, build_case_file, build_context, default_db  # noqa: E402
from loop import MAX_TURNS, Recorder, run_interpret, run_plan_step  # noqa: E402
from policy import fallback_row  # noqa: E402
from schema import OUTPUT_COLUMNS  # noqa: E402

# ------------------------------------------------------------------------------------------------
# Settings
# ------------------------------------------------------------------------------------------------
SETTINGS = {
    "model": "claude-opus-5-5",        # same model for S2 and S3, and for both backends (§11.1); open item §9
    "max_turns": MAX_TURNS,
    "max_tokens": 16000,
    "effort": None,                     # None = the model's default (medium on Opus 5.5)
    "server_fallbacks": True,           # refusal fallbacks on the API (claude-api skill default)
    "version_rule": "strict",           # D7
    "api_concurrency": 4,
    "cli_concurrency": 3,               # §11.5: 3-4 processes
    "cli_timeout_s": 300,
    "cli_json_schema": True,            # setup check 2026-12-13 (CLI 2.1.346): --json-schema returns structured_output
}
# USD per million tokens (claude-api skill pricing table, cached 2026-11-03). Cache writes (5-minute TTL) are
# priced at 1.25x input and cache reads at the listed rate.
PRICES = {
    "claude-opus-5-5":   {"input": 4.00, "output": 20.00, "cache_read": 0.20, "cache_write": 5.00},
    "claude-sonnet-5-5": {"input": 2.00, "output": 10.00, "cache_read": 0.10, "cache_write": 2.50},
    "claude-haiku-5-5":  {"input": 0.10, "output": 0.50, "cache_read": 0.01, "cache_write": 0.125},
    "claude-opus-4-8":   {"input": 5.00, "output": 25.00, "cache_read": 0.50, "cache_write": 6.25},
    "claude-sonnet-5":   {"input": 2.00, "output": 10.00, "cache_read": 0.20, "cache_write": 2.50},
}
REQUEST_SETS = {"scored": "marketing_requests.csv", "sample": "sample_marketing_requests.csv"}


def make_backend(name: str, model: str):
    if name == "api":
        return ApiBackend(model=model, max_tokens=SETTINGS["max_tokens"], effort=SETTINGS["effort"],
                          server_fallbacks=SETTINGS["server_fallbacks"])
    if name == "cli":
        return CliBackend(model=model, timeout=SETTINGS["cli_timeout_s"], use_json_schema=SETTINGS["cli_json_schema"])
    raise ValueError(name)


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


def run_case(case_id: str, backend, recorder: Recorder, db: DB | None = None) -> CaseResult:
    db = db or default_db()
    rec = recorder.for_case(case_id)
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
        s3 = run_plan_step(backend, ctx, rec, max_turns=SETTINGS["max_turns"])  # S3 + G3
    except UsageLimitError:
        raise
    except BackendError as e:
        rec.event("fallback", reason=f"backend error: {e}")
        plan = fallback_row(ctx, f"model call failed: {e}")
        return CaseResult(case_id, plan.to_csv_row(case_id), "fallback", "n/a", reason=str(e),
                          seconds=time.monotonic() - t0)
    row = s3.plan.to_csv_row(case_id)                                          # S4
    rec.event("case_done", label=s3.label, reason=s3.reason, turns=s3.turns, interpret=s2.label)
    return CaseResult(case_id, row, s3.label, s2.label, s3.turns, s3.tool_calls, s3.violations_first_submit,
                      s3.reason, time.monotonic() - t0)


# ------------------------------------------------------------------------------------------------
# Batch
# ------------------------------------------------------------------------------------------------

def request_ids(set_name: str) -> list[str]:
    with open(ROOT / "dataset" / REQUEST_SETS[set_name], encoding="utf-8", newline="") as fh:
        return [r["case_id"] for r in csv.DictReader(fh)]


def write_output(rows: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=OUTPUT_COLUMNS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def run_batch(case_ids: list[str], backend_name: str, model: str, run_id: str | None = None,
              out_path: Path | None = None, concurrency: int | None = None) -> tuple[str, list[CaseResult]]:
    run_id = run_id or time.strftime("%Y%m%d-%H%M%S") + f"-{backend_name}"
    run_dir = CODE / "runs" / run_id
    recorder = Recorder(run_dir, run_id, backend_name)
    backend = make_backend(backend_name, model)
    db = default_db()
    conc = concurrency or SETTINGS[f"{backend_name}_concurrency"]
    (run_dir / "config.json").write_text(json.dumps({
        "run_id": run_id, "backend": backend_name, "model": model, "settings": SETTINGS, "cases": case_ids,
        "started": time.strftime("%Y-%m-%dT%H:%M:%S%z")}, indent=1), encoding="utf-8")
    results: dict[str, CaseResult] = {}
    stop = threading.Event()

    def one(cid: str):
        if stop.is_set():
            return None
        try:
            return run_case(cid, backend, recorder, db)
        except UsageLimitError as e:
            stop.set()
            print(f"STOP: usage limit reached ({e}); no further cases start.", file=sys.stderr)
            return None
        except Exception as e:                    # a harness bug: record it, write the safe row, keep going
            recorder.for_case(cid).event("harness_error", error=repr(e), traceback=traceback.format_exc())
            ctx = build_context(build_case_file(cid, db), db)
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
            print(f"{r.case_id}: {r.label} (S2 {r.interpret_label}, {r.turns} turns, {r.seconds:.0f}s)"
                  + (f" - {r.reason}" if r.reason else ""), flush=True)
    ordered = [results[c] for c in case_ids if c in results]
    write_output([r.row for r in ordered], out_path or (run_dir / "output.csv"))
    return run_id, ordered


# ------------------------------------------------------------------------------------------------
# Usage report (§8): only backend=api lines of the run that produced output.csv
# ------------------------------------------------------------------------------------------------

def _cost(model: str, u: dict) -> float | None:
    p = PRICES.get(model)
    if not p:
        return None
    return (u["input_tokens"] * p["input"] + u["output_tokens"] * p["output"]
            + u["cache_read_input_tokens"] * p["cache_read"] + u["cache_creation_input_tokens"] * p["cache_write"]) / 1e6


def usage_report(run_id: str, out_path: Path | None = None, n_requests: int | None = None) -> Path:
    run_dir = CODE / "runs" / run_id
    lines = [json.loads(x) for x in (run_dir / "usage.jsonl").read_text(encoding="utf-8").splitlines() if x.strip()]
    api = [x for x in lines if x.get("backend") == "api"]
    if not api:
        raise SystemExit(f"run {run_id} has no backend=api usage lines; the report is built only from an API run")
    cfg = json.loads((run_dir / "config.json").read_text(encoding="utf-8"))
    n = n_requests or len(cfg["cases"])
    keys = ["input_tokens", "output_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"]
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
    out = [f"# Token usage and cost: run `{run_id}`", "",
           f"- Provider: Anthropic (Claude API, `anthropic` Python SDK). Backend: api.",
           f"- Requests in the run: {n}", f"- Model calls: {tot['calls']}", "",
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
    out += ["", f"- Average tokens per request: {all_tokens(tot) / n:,.0f}",
            f"- Estimated total cost: ${total_cost:.4f}", f"- Estimated cost per request: ${total_cost / n:.4f}", "",
            "Prices (USD per million tokens): " + "; ".join(
                f"{k}: in {v['input']}, out {v['output']}, cache read {v['cache_read']}, cache write {v['cache_write']}"
                for k, v in PRICES.items() if k in per) + ".",
            "Costs are estimates from token counts and list prices, not invoices."]
    path = out_path or (ROOT / "evaluation" / "usage_report.md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    return path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--backend", choices=["api", "cli"], default="api")
    ap.add_argument("--model", default=SETTINGS["model"])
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
        print(usage_report(a.usage_report))
        return
    if not (a.cases or a.set):
        ap.error("give --cases or --set")
    ids = [c.strip() for c in a.cases.split(",")] if a.cases else request_ids(a.set)
    out = a.out or (ROOT / "output.csv" if a.set == "scored" else None)
    run_id, results = run_batch(ids, a.backend, a.model, a.run_id, out, a.concurrency)
    labels = {}
    for r in results:
        labels[r.label] = labels.get(r.label, 0) + 1
    print(f"run {run_id}: {len(results)}/{len(ids)} cases written; labels {labels}")
    if a.backend == "api" and a.set == "scored":
        print(usage_report(run_id, n_requests=len(ids)))


if __name__ == "__main__":
    main()
