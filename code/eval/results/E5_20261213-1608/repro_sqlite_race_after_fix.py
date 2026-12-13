"""E5 rerun: confirm S-15 offline (no model calls). Run from the repository root:

  python code/eval/results/E5_20261213-1608/repro_sqlite_race_after_fix.py

Same probe8 x 20 stress as ../E5_20261213-1548/repro_sqlite_race.py, compared with fresh single-thread builds:
  A. production path: each worker thread calls db.default_db() itself (thread-local since S-15), as run_batch does
  B. the old bug: the main thread's default_db() passed to every worker. S-15 turns the same-thread check on,
     so this should now raise every time instead of returning silently wrong case files
  C. one explicit DB() per thread
at 3 threads (cli_concurrency) and 12 threads (api_concurrency).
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


def stress(workers: int, mode: str) -> dict:
    main_db = dbmod.default_db()
    local = threading.local()

    def conn():
        if mode == "A_default_db_per_worker":
            return dbmod.default_db()
        if mode == "B_main_db_shared":
            return main_db
        if not hasattr(local, "db"):
            local.db = dbmod.DB()
        return local.db

    def one(cid):
        try:
            return "same" if dbmod.build_case_file(cid, conn()).model_dump_json() == TRUTH[cid] else "silent"
        except Exception as e:  # noqa: BLE001
            return f"{type(e).__name__}: {str(e).splitlines()[0][:90]}"

    res = collections.Counter()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for r in pool.map(one, CASES * ROUNDS):
            res[r] += 1
    return {"workers": workers, "mode": mode, "builds": sum(res.values()), "identical": res.pop("same", 0),
            "silently_different": res.pop("silent", 0), "raised": dict(res)}


if __name__ == "__main__":
    for mode in ("A_default_db_per_worker", "B_main_db_shared", "C_explicit_db_per_thread"):
        for w in (3, 12):
            print(json.dumps(stress(w, mode)))
