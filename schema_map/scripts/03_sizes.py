"""Step 3: sizes of every source (sqlite tables, CSVs, briefs, media). Writes schema_map/out/sizes.json."""
import csv, json, sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DS = ROOT / "dataset"
OUT = ROOT / "schema_map" / "out"

rows = []
for db in sorted(DS.glob("*.sqlite")):
    con = sqlite3.connect(f"file:{db.as_posix()}?mode=ro", uri=True)
    for (t,) in con.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'"):
        ncol = len(con.execute(f'pragma table_info("{t}")').fetchall())
        n = con.execute(f'select count(*) from "{t}"').fetchone()[0]
        rows.append(dict(source=db.name, table=t, columns=ncol, rows=n))
    con.close()
for f in ["marketing_requests.csv", "sample_marketing_requests.csv", "sample_output.csv", "output.csv"]:
    with open(DS / f, encoding="utf-8", newline="") as fh:
        r = list(csv.reader(fh))
    rows.append(dict(source=f, table="(csv)", columns=len(r[0]), rows=len(r) - 1))
briefs = list((DS / "campaign_briefs").glob("*.md"))
rows.append(dict(source="campaign_briefs/", table="(markdown)", columns=None, rows=len(briefs)))
media = [p for p in (DS / "media").rglob("*") if p.is_file()]
rows.append(dict(source="media/", table="(files)", columns=None, rows=len(media)))

(OUT / "sizes.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
for r in rows:
    print(f"| {r['source']} | {r['table']} | {r['columns'] if r['columns'] is not None else '–'} | {r['rows']:,} |")
