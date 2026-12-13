"""Shared fixtures for the T0 tests: the 37 labelled samples and their case files."""
import csv
import sys
from functools import lru_cache
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

from db import DATASET, build_case_file, build_context, default_db  # noqa: E402
from schema import FinalPlan  # noqa: E402


@lru_cache(maxsize=1)
def sample_rows() -> dict[str, dict]:
    with open(DATASET / "sample_output.csv", encoding="utf-8", newline="") as fh:
        return {r["case_id"]: r for r in csv.DictReader(fh)}


@lru_cache(maxsize=None)
def case_file(case_id: str):
    return build_case_file(case_id)


@lru_cache(maxsize=None)
def context(case_id: str):
    return build_context(case_file(case_id))


def sample_plan(case_id: str) -> FinalPlan:
    return FinalPlan.from_csv_row(sample_rows()[case_id])


__all__ = ["sample_rows", "case_file", "context", "sample_plan", "default_db", "DATASET"]
