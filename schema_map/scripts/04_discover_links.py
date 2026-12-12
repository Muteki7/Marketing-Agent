"""Step 4: brute-force link discovery. For every ID-like column, test it against every other
column holding the same ID prefix. Writes schema_map/out/discovered_links.json."""
import json
from collections import Counter
from common import load_all, id_pattern, link_stats, OUT

data = load_all()
tables = {k: v for k, v in data.items() if k not in ("all_requests",)}

# Which columns hold IDs, and which prefix?
id_cols = []
for t, rows in tables.items():
    if not rows:
        continue
    for c in rows[0]:
        if c.startswith("_") or c.endswith("_json"):
            continue
        pats = Counter(id_pattern(r.get(c)) for r in rows if r.get(c) not in (None, ""))
        if pats and pats.most_common(1)[0][0]:
            p, n = pats.most_common(1)[0]
            uniq = len(set(r[c] for r in rows if r.get(c))) == sum(1 for r in rows if r.get(c))
            id_cols.append(dict(table=t, col=c, prefix=p, unique=uniq))

print("ID columns found:")
for ic in id_cols:
    print(f"  {ic['table']}.{ic['col']} prefix={ic['prefix']} unique={ic['unique']}")

# Test every ordered pair with same prefix where the parent side is unique OR both non-unique.
found = []
for a in id_cols:
    for b in id_cols:
        if a is b or a["prefix"] != b["prefix"] or a["table"] == b["table"]:
            continue
        if not b["unique"] and a["unique"]:
            continue  # orient parent = unique side
        s = link_stats(tables[a["table"]], a["col"], tables[b["table"]], b["col"])
        if s["match_rate"]:
            found.append(dict(child=f"{a['table']}.{a['col']}", parent=f"{b['table']}.{b['col']}",
                              parent_unique=b["unique"], **s))

(OUT / "discovered_links.json").write_text(json.dumps(found, indent=1), encoding="utf-8")
print(f"\n{len(found)} candidate links (child -> parent): match_rate, unmatched_rows, cardinality")
for f in found:
    tag = "PK" if f["parent_unique"] else "  "
    print(f"  {f['child']:<34} -> {tag} {f['parent']:<30} match={f['match_rate']:<6} "
          f"unmatched={f['unmatched_rows']:<4} cover={f['parent_coverage']:<6} {f['card_short']}")
