"""Step 1: inventory every sqlite DB (read-only). Writes schema_map/out/inventory.json.
Prints a compact summary (< 100 lines)."""
import json, sqlite3, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DS = ROOT / "dataset"
OUT = ROOT / "schema_map" / "out"
OUT.mkdir(parents=True, exist_ok=True)


def ro(path):
    return sqlite3.connect(f"file:{path.as_posix()}?mode=ro", uri=True)


inv = {}
for db in sorted(DS.glob("*.sqlite")):
    con = ro(db)
    tables = [r[0] for r in con.execute(
        "select name from sqlite_master where type='table' and name not like 'sqlite_%' order by name")]
    views = [r[0] for r in con.execute("select name from sqlite_master where type='view'")]
    dbinfo = {"tables": {}, "views": views}
    for t in tables:
        cols = [dict(cid=c[0], name=c[1], type=c[2], notnull=c[3], pk=c[5])
                for c in con.execute(f'pragma table_info("{t}")')]
        fks = [dict(col=f[3], ref_table=f[2], ref_col=f[4])
               for f in con.execute(f'pragma foreign_key_list("{t}")')]
        n = con.execute(f'select count(*) from "{t}"').fetchone()[0]
        ddl = con.execute("select sql from sqlite_master where name=?", (t,)).fetchone()[0]
        dbinfo["tables"][t] = dict(rows=n, columns=cols, declared_fks=fks, ddl=ddl)
    inv[db.name] = dbinfo
    con.close()

(OUT / "inventory.json").write_text(json.dumps(inv, indent=1), encoding="utf-8")

for db, d in inv.items():
    print(f"## {db}  tables={len(d['tables'])} views={len(d['views'])}")
    for t, ti in d["tables"].items():
        pk = [c["name"] for c in ti["columns"] if c["pk"]]
        fk = [f"{f['col']}->{f['ref_table']}.{f['ref_col']}" for f in ti["declared_fks"]]
        print(f"  {t}: rows={ti['rows']} cols={len(ti['columns'])} pk={pk} fk={fk}")
