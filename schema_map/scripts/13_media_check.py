"""Step 13: check ads.media_path -> real files. Record name, type, size, dimensions (JPEG SOF header)
and video length (MP4 mvhd box). Header bytes only; no content is viewed.
Writes schema_map/out/media.json."""
import json, struct
from collections import Counter
from pathlib import Path
from common import load_all, DS, OUT


def jpeg_dims(p):
    with open(p, "rb") as f:
        if f.read(2) != b"\xff\xd8":
            return None
        while True:
            b = f.read(1)
            while b and b != b"\xff":
                b = f.read(1)
            while b == b"\xff":
                b = f.read(1)
            if not b:
                return None
            marker = b[0]
            if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
                continue
            seglen = struct.unpack(">H", f.read(2))[0]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                f.read(1)
                h, w = struct.unpack(">HH", f.read(4))
                return w, h
            f.seek(seglen - 2, 1)


def mp4_info(p):
    """Walk top-level boxes to moov/mvhd (duration) and moov/trak/tkhd (width/height)."""
    data = Path(p).read_bytes()
    out = {}

    def walk(buf, start, end, depth=0):
        i = start
        while i + 8 <= end:
            size, typ = struct.unpack(">I4s", buf[i:i + 8])
            hdr = 8
            if size == 1:
                size = struct.unpack(">Q", buf[i + 8:i + 16])[0]
                hdr = 16
            elif size == 0:
                size = end - i
            if size < hdr:
                break
            typ = typ.decode("latin1")
            body = i + hdr
            if typ in ("moov", "trak", "mdia"):
                walk(buf, body, i + size, depth + 1)
            elif typ == "mvhd":
                v = buf[body]
                if v == 1:
                    ts, dur = struct.unpack(">IQ", buf[body + 20:body + 32])
                else:
                    ts, dur = struct.unpack(">II", buf[body + 12:body + 20])
                out["duration_s"] = round(dur / ts, 3) if ts else None
            elif typ == "tkhd" and "width" not in out:
                w, h = struct.unpack(">II", buf[i + size - 8:i + size])
                if w and h:
                    out["width"], out["height"] = w >> 16, h >> 16
            i += size

    walk(data, 0, len(data))
    return out


d = load_all()
files = {p.relative_to(DS).as_posix(): p for p in (DS / "media").rglob("*") if p.is_file()}
# A media_path cell can hold several newline-separated paths (carousel ads).
refs = Counter(p.strip() for a in d["ads"] if a["media_path"] for p in a["media_path"].splitlines() if p.strip())
multi = Counter(len([p for p in a["media_path"].splitlines() if p.strip()]) for a in d["ads"] if a["media_path"])
print("paths per ad media_path cell:", sorted(multi.items()))
missing = sorted(p for p in refs if p not in files)
unref = sorted(p for p in files if p not in refs)
meta = {}
for rel, p in files.items():
    ext = p.suffix.lower().lstrip(".")
    m = dict(name=p.name, type=ext, size_bytes=p.stat().st_size, referenced_by=refs.get(rel, 0))
    try:
        if ext in ("jpg", "jpeg"):
            wh = jpeg_dims(p)
            if wh:
                m["width"], m["height"] = wh
        elif ext == "mp4":
            m.update(mp4_info(p))
    except Exception as e:  # header parse failure is recorded, not fatal
        m["parse_error"] = str(e)[:80]
    meta[rel] = m

shared = {p: n for p, n in refs.items() if n > 1}
R = dict(files=len(files), referenced_paths=len(refs), paths_per_cell=sorted(multi.items()),
         ads_with_media=sum(1 for a in d["ads"] if a["media_path"]),
         missing=missing, unreferenced=unref, paths_shared_by_multiple_ads=len(shared), media=meta)
(OUT / "media.json").write_text(json.dumps(R, indent=1), encoding="utf-8")

print(f"files on disk={len(files)} distinct paths in ads={len(refs)} ads with media={R['ads_with_media']}")
print(f"missing (path in ads, no file)={len(missing)} {missing[:5]}")
print(f"unreferenced files={len(unref)} {unref[:5]}")
print(f"paths shared by >1 ad={len(shared)} max share={max(shared.values()) if shared else 0}")
print("types:", Counter(m["type"] for m in meta.values()))
print("jpg dims:", Counter((m.get("width"), m.get("height")) for m in meta.values() if m["type"] == "jpg").most_common(4))
print("mp4 dims:", Counter((m.get("width"), m.get("height")) for m in meta.values() if m["type"] == "mp4").most_common(4))
durs = sorted(m.get("duration_s") or 0 for m in meta.values() if m["type"] == "mp4")
print("mp4 duration s: min", durs[0] if durs else None, "max", durs[-1] if durs else None, "n", len(durs))
print("size bytes: min", min(m["size_bytes"] for m in meta.values()), "max", max(m["size_bytes"] for m in meta.values()))
print("parse errors:", sum(1 for m in meta.values() if "parse_error" in m))
# Do video segments fall within the video's length?
ads = {a["ad_id"]: a for a in d["ads"]}
dels = {x["delivery_id"]: x for x in d["delivery_report"]}
over = Counter()
for v in d["video_segment_metrics"]:
    mp = ads[dels[v["delivery_id"]]["ad_id"]]["media_path"].splitlines()[0].strip()
    dur = meta.get(mp, {}).get("duration_s")
    over["no duration" if dur is None else ("within video" if v["segment_end_ms"] / 1000 <= dur + 0.05 else "BEYOND video end")] += 1
print("video segments vs video length:", dict(over))
R["segments_vs_length"] = dict(over)
(OUT / "media.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
