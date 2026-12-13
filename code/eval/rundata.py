"""Read a finished run from code/runs/<run_id>/: plans, case summaries, policy lines, trace events, usage."""
from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

from pydantic import ValidationError  # noqa: E402

from db import DATASET, apply_stated_values, build_case_file, build_context  # noqa: E402
from schema import CaseContext, FinalPlan, Interpretation  # noqa: E402

RUNS = CODE / "runs"


def _jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]


@lru_cache(maxsize=1)
def references() -> dict[str, FinalPlan]:
    with open(DATASET / "sample_output.csv", encoding="utf-8", newline="") as fh:
        return {r["case_id"]: FinalPlan.from_csv_row(r) for r in csv.DictReader(fh)}


@dataclass
class RunData:
    run_id: str
    dir: Path
    config: dict
    rows: dict[str, dict]                      # case_id -> output.csv row
    cases: dict[str, dict]                     # case_id -> cases.jsonl line
    policy: dict[str, list[dict]]              # case_id -> policy.jsonl lines
    usage: dict[str, list[dict]]               # case_id -> usage.jsonl lines
    traces: dict[str, list[dict]] = field(default_factory=dict)

    def plan(self, case_id: str) -> FinalPlan | None:
        row = self.rows.get(case_id)
        if row is None:
            return None
        try:
            return FinalPlan.from_csv_row(row)
        except (ValidationError, json.JSONDecodeError, KeyError):
            return None

    def trace(self, case_id: str) -> list[dict]:
        if case_id not in self.traces:
            self.traces[case_id] = _jsonl(self.dir / "traces" / f"{case_id}.jsonl")
        return self.traces[case_id]

    def events(self, case_id: str, name: str) -> list[dict]:
        return [e for e in self.trace(case_id) if e.get("event") == name]

    def interpretation_raw(self, case_id: str) -> dict | None:
        """The interpretation the run used: the accepted one, else the salvaged one."""
        for e in reversed(self.events(case_id, "interpretation")):
            if "value" in e and (e.get("accepted") or e.get("attempt") in ("salvage", "failed")):
                return e["value"]
        return None

    def context(self, case_id: str) -> CaseContext:
        """Rebuild the case context the gate saw, including S2's stated values and interpretation."""
        cf = build_case_file(case_id)
        raw = self.interpretation_raw(case_id)
        interp = None
        if raw is not None:
            ctx0 = build_context(cf)
            try:
                interp = Interpretation.model_validate(raw, context={"case": ctx0})
            except ValidationError:
                interp = None
        if interp and interp.stated_values:
            cf = apply_stated_values(cf, {v.ad_id: v.usd for v in interp.stated_values})
        return build_context(cf, interpretation=interp)


def load_run(run_id: str) -> RunData:
    d = RUNS / run_id
    if not d.is_dir():
        raise FileNotFoundError(f"no run directory {d}")
    cfg = json.loads((d / "config.json").read_text(encoding="utf-8")) if (d / "config.json").exists() else {}
    rows = {}
    if (d / "output.csv").exists():
        with open(d / "output.csv", encoding="utf-8", newline="") as fh:
            rows = {r["case_id"]: r for r in csv.DictReader(fh)}
    cases = {x["case_id"]: x for x in _jsonl(d / "cases.jsonl")}
    pol, use = defaultdict(list), defaultdict(list)
    for x in _jsonl(d / "policy.jsonl"):
        pol[x["case_id"]].append(x)
    for x in _jsonl(d / "usage.jsonl"):
        use[x["case_id"]].append(x)
    return RunData(run_id, d, cfg, rows, cases, dict(pol), dict(use))
