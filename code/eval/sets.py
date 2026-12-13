"""The fixed case sets of eval_plan.md §3. Do not reshuffle (E-D1)."""
from __future__ import annotations

import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CODE = ROOT / "code"
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

from db import DATASET  # noqa: E402

DEV10 = ["case_01", "case_03", "case_06", "case_11", "case_12", "case_13", "case_16", "case_24", "case_30", "case_636"]
DEV25 = DEV10 + ["case_02", "case_05", "case_07", "case_08", "case_09", "case_14", "case_15", "case_17", "case_19",
                 "case_20", "case_21", "case_23", "case_25", "case_31", "case_35"]
HOLDOUT12 = ["case_04", "case_10", "case_18", "case_22", "case_26", "case_27", "case_28", "case_29", "case_32",
             "case_33", "case_34", "case_637"]
PROBE8 = ["case_59", "case_145", "case_36", "case_44", "case_54", "case_219", "case_38", "case_50"]
API3 = ["case_01", "case_12", "case_16"]

SETS = {"dev10": DEV10, "dev25": DEV25, "holdout12": HOLDOUT12, "probe8": PROBE8, "api3": API3}
LABELLED = frozenset(DEV25 + HOLDOUT12)          # the 37 samples with a reference plan


def _ids(fname: str) -> list[str]:
    with open(DATASET / fname, encoding="utf-8", newline="") as fh:
        return [r["case_id"] for r in csv.DictReader(fh)]


def resolve(spec: str) -> list[str]:
    """A set name, 'samples' (all 37), 'scored' (all 500), or comma-separated case IDs."""
    if spec in SETS:
        return list(SETS[spec])
    if spec == "samples":
        return _ids("sample_marketing_requests.csv")
    if spec == "scored":
        return _ids("marketing_requests.csv")
    return [c.strip() for c in spec.split(",") if c.strip()]
