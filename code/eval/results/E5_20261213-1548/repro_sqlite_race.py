"""E5 finding 1: reproduce case_36's harness error offline (no model calls). Run from the repository root:

  python code/eval/results/E5_20261213-1548/repro_sqlite_race.py

1. builds case_36's case file alone, on one thread (expected: works)
2. builds the probe8 case files repeatedly from N threads that share one db.default_db() connection, as
   run.run_batch does (cli_concurrency 3, api_concurrency 12), and counts exceptions and *silent* errors
   (a build that returns without raising but differs from the single-thread build)
3. the same with one connection per thread (expected: no errors)
4. checks every case file recorded in the E3, E4 and E5 traces (candidate/scope/comparison counts and JSON
   length, run.py's case_file event) against a single-thread rebuild
"""
import collections
import json
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT / "code"))

import db as dbmod  # noqa: E402
from eval.sets import resolve  # noqa: E402

CASES = resolve("probe8")
ROUNDS = 20
TRUTH = {c: dbmod.build_case_file(c, dbmod.DB()).model_dump_json() for c in CASES}


def stress(workers: int, shared: bool) -> dict:
    errs, ok, silent = collections.Counter(), 0, 0
    shared_db = dbmod.default_db()
    local = threading.local()

    def conn():
        if shared:
            return shared_db
        if not hasattr(local, "db"):
            local.db = dbmod.DB()
        return local.db

    def one(cid):
        try:
            return "same" if dbmod.build_case_file(cid, conn()).model_dump_json() == TRUTH[cid] else "silent"
        except Exception as e:  # noqa: BLE001  sqlite3.InterfaceError, IndexError, KeyError, ... all seen
            return f"{type(e).__name__}: {str(e).splitlines()[0][:80]}"

    with ThreadPoolExecutor(max_workers=workers) as pool:
        for r in pool.map(one, CASES * ROUNDS):
            if r == "same":
                ok += 1
            elif r == "silent":
                silent += 1
            else:
                errs[r] += 1
    return {"workers": workers, "shared_connection": shared, "builds": ok + silent + sum(errs.values()),
            "identical": ok, "silently_different": silent, "raised": sum(errs.values()),
            "exceptions": dict(errs.most_common())}


def check_recorded_runs() -> dict:
    runs = ROOT / "code" / "runs"
    out, truth = {}, {}
    for rdir in sorted(p for p in runs.iterdir() if p.name.startswith(("E3-", "E4-", "E5-"))):
        bad, n = [], 0
        for f in sorted((rdir / "traces").glob("*.jsonl")):
            ev = next((json.loads(x) for x in open(f, encoding="utf-8") if '"case_file"' in x), None)
            if ev is None:
                continue                       # S1 raised (the harness error), so no case file was recorded
            n += 1
            if f.stem not in truth:
                cf = dbmod.build_case_file(f.stem, dbmod.DB())
                truth[f.stem] = (len(cf.candidates), len(cf.scopes), len(cf.comparisons), len(cf.model_dump_json()))
            got = (ev["candidates"], ev["scopes"], ev["comparisons"], ev["chars"])
            if got != truth[f.stem]:
                bad.append({"case": f.stem, "recorded": got, "rebuilt": truth[f.stem]})
        out[rdir.name] = {"case_files_checked": n, "mismatches": bad}
    return out


if __name__ == "__main__":
    dbmod.build_case_file("case_36", dbmod.DB())
    print("1. case_36 alone, one thread: built OK")
    for w in (3, 12):
        print("2.", json.dumps(stress(w, shared=True)))
    for w in (3, 12):
        print("3.", json.dumps(stress(w, shared=False)))
    print("4.", json.dumps(check_recorded_runs(), indent=1))
