"""Count submitted rows that overspend a shared cap stated only in the request's question. Offline, read-only.

  python docs/check_shared_caps.py

Some scored questions say "The shared cap covers ad_A and ad_B together" and give dated amounts. The agent has no
typed field for that constraint and gate G3 does not check it, so evaluation/evaluation.md can mark such a row
`pass`. The cap in force is the latest one effective on or before `as_of`.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def rows(path: str) -> dict[str, dict]:
    csv.field_size_limit(10 ** 9)
    with open(ROOT / path, encoding="utf-8", newline="") as fh:
        return {r["case_id"]: r for r in csv.DictReader(fh)}


def main() -> None:
    plans, checked, over = rows("Final_submission/output.csv"), 0, []
    for cid, req in rows("dataset/marketing_requests.csv").items():
        q = req["question"]
        ads = re.search(r"shared cap covers (ad_\d+) and (ad_\d+) together", q)
        caps = re.findall(r"shared cap published and effective on (\d{4}-\d\d-\d\d) (?:was|is) \$(\d+)", q)
        in_force = [c for c in caps if c[0] <= req["as_of"]]
        if not ads or not in_force:
            continue
        checked += 1
        cap = float(max(in_force)[1])
        spent = sum(a["allocation_usd"] for a in json.loads(plans[cid]["allocations_json"])
                    if a["ad_variant_id"] in ads.groups())
        if spent > cap:
            over.append(cid)
            print(f"{cid}: ${spent:g} allocated, shared cap ${cap:g}, over by ${spent - cap:g}")
    print(f"{len(over)} of {checked} requests that state a shared cap are over it")


if __name__ == "__main__":
    main()
