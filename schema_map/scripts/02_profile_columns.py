"""Step 2: profile every column (read-only). Writes schema_map/out/profile.json.
Per column: declared type, nulls, distinct, id-prefix pattern, 2 short samples."""
import json, re, sqlite3
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DS = ROOT / "dataset"
OUT = ROOT / "schema_map" / "out"


def ro(path):
    return sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)


def pattern(v):
    """Turn 'outcome-report_0012' into 'outcome-report_#' to detect ID namespaces."""
    if not isinstance(v, str):
        return type(v).__name__
    if len(v) > 40 or " " in v:
        return "text"
    return re.sub(r"\d+", "#", v)


def short(v, n=40):
    s = str(v).replace("\n", " ")
    return s if len(s) <= n else s[:n] + "…"


prof = {}
for db in sorted(DS.glob("*.sqlite")):
    con = ro(db)
    t = con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'").fetchone()[0]
    cols = [(c[1], c[2]) for c in con.execute(f'pragma table_info("{t}")')]
    total = con.execute(f'select count(*) from "{t}"').fetchone()[0]
    prof[t] = {"db": db.name, "rows": total, "columns": {}}
    print(f"## {t} ({db.name}) rows={total}")
    for name, typ in cols:
        vals = [r[0] for r in con.execute(f'select "{name}" from "{t}"')]
        nn = [v for v in vals if v is not None and v != ""]
        pats = Counter(pattern(v) for v in nn).most_common(3)
        distinct = len(set(map(str, nn)))
        samples = [short(v) for v in list(dict.fromkeys(map(str, nn)))[:2]]
        prof[t]["columns"][name] = dict(type=typ, nulls=len(vals) - len(nn), distinct=distinct,
                                        patterns=pats, samples=samples)
        ptxt = ",".join(f"{p}x{c}" for p, c in pats)
        print(f"  {name:<28}{typ:<8} null={len(vals)-len(nn):<5} dist={distinct:<5} pat={short(ptxt,38):<40} eg={samples}")
    con.close()

(OUT / "profile.json").write_text(json.dumps(prof, indent=1, ensure_ascii=False), encoding="utf-8")
