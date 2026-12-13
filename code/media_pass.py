"""One-time, cached vision pre-pass over the creative media (images and video frames).

  python code/media_pass.py --dry-run                    # inventory, frame plan, token and cost estimate (no key)
  python code/media_pass.py --check                      # confirm the model accepts images (Models API, no tokens)
  python code/media_pass.py --limit 2 --max-usd 0.10     # try two files first
  python code/media_pass.py --max-usd 1.00               # every file not yet cached

Each media file referenced by ads.sqlite is described once by claude-haiku-5-5:
  * images: the file itself
  * videos: frames about once per second plus every video-segment boundary, labelled with their timestamp
    (milliseconds from the start of the original video, the same clock as video_segment_metrics)
Results go to code/media_cache/descriptions.json, keyed by media path and tagged with the file's sha256, the
model and the prompt hash; a file whose key is unchanged is never sent again. Usage goes to
code/media_cache/usage.jsonl (backend api, step VISION) and gets its own section in usage_report.md.

Budget: --max-usd is a hard cap. Before each call, the call's worst case (its estimated input plus max_tokens
of output) must fit in what is left; after each call the real usage is charged. The API key is read from the
environment or the repository-root .env, and is never printed or logged.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import math
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

CODE = Path(__file__).resolve().parent
ROOT = CODE.parent
if str(CODE) not in sys.path:
    sys.path.insert(0, str(CODE))

import re  # noqa: E402

from pydantic import BaseModel, Field, ValidationError, model_validator  # noqa: E402

from db import DATASET, default_db, media_paths  # noqa: E402
from tools import inline_refs  # noqa: E402

MODEL = "claude-haiku-5-5"            # user decision 2026-12-13
PRICES = {"input": 0.10, "output": 0.50}   # USD per million tokens (run.py PRICES); prompts are well under 100K
CACHE_DIR = CODE / "media_cache"
DESCRIPTIONS = CACHE_DIR / "descriptions.json"
USAGE = CACHE_DIR / "usage.jsonl"
PROMPT = CODE / "prompts" / "vision.md"
MAX_TOKENS = 4000                     # per image call; bounds the worst-case cost of each call
MAX_TOKENS_VIDEO = 8000               # videos write a timeline; 4000 truncated two long ones
EFFORT = "low"                        # description task: little thinking needed
FRAME_STEP_S = 1.0
MAX_FRAMES = 60
MAX_EDGE = 800                        # frames are downscaled so the long edge is at most this
TEXT_OVERHEAD_TOKENS = 900            # system prompt, tool schema and instructions, per call (estimate)
LABEL_TOKENS = 12                     # per frame label


MARKUP_RE = re.compile(r"</[a-z_]+>|<parameter\b|<invoke\b|antml:")


LEAK_RE = re.compile(r'</(\w+)>\s*<parameter name="(\w+)">')


def salvage_leaked_fields(raw: dict) -> dict | None:
    """Undo a known Haiku failure: later tool fields written inside an earlier string field, e.g.
    setting = '...</setting>\n<parameter name="timeline">[{...}]'. Each leaked piece moves to the field it names
    (JSON for lists). Returns None if nothing leaked or a piece cannot be placed; the caller re-validates."""
    out = dict(raw)
    changed = False
    for key, val in raw.items():
        if not isinstance(val, str) or not LEAK_RE.search(val):
            continue
        parts = LEAK_RE.split(val)              # [head, closed, name, rest, closed, name, rest, ...]
        out[key] = parts[0].strip()
        for i in range(1, len(parts), 3):
            name, rest = parts[i + 1], parts[i + 2].strip()
            rest = re.sub(rf"</{name}>\s*$", "", rest).strip()
            if name not in MediaDescription.model_fields or out.get(name) not in (None, "", []):
                return None
            ann = str(MediaDescription.model_fields[name].annotation)
            try:
                out[name] = json.loads(rest) if ("list" in ann or "float" in ann) else rest
            except json.JSONDecodeError:
                return None
            changed = True
    return out if changed else None


class TimelineEntry(BaseModel):
    start_s: float
    end_s: float
    shows: str
    on_screen_text: list[str] = Field(default_factory=list)


class MediaDescription(BaseModel):
    summary: str
    on_screen_text: list[str] = Field(default_factory=list, description="all visible text, verbatim")
    people: str | None = None
    products: str | None = Field(default=None, description="product, units or cups, packaging, phone or app screens")
    setting: str | None = Field(default=None, description="location and background")
    brand_elements: list[str] = Field(default_factory=list)
    call_to_action_visible: str | None = Field(default=None, description="CTA text or button visible, verbatim")
    timeline: list[TimelineEntry] = Field(default_factory=list, description="videos only, in time order")
    first_product_or_demo_s: float | None = None
    first_cta_s: float | None = None

    @model_validator(mode="after")
    def no_markup(self):
        """Reject tool-call markup leaked into a field (seen once on Haiku: '...</products>\n<parameter name=...')."""
        def strings(x):
            if isinstance(x, str):
                yield x
            elif isinstance(x, dict):
                for v in x.values():
                    yield from strings(v)
            elif isinstance(x, list):
                for v in x:
                    yield from strings(v)
        for t in strings(self.model_dump()):
            if MARKUP_RE.search(t):
                raise ValueError("a field contains tool-call markup (e.g. </products> or <parameter ...>); put each "
                                 "value in its own field as plain text")
        return self


TOOL = {"name": "record_media_description",
        "description": "Record the factual description of the creative.",
        "input_schema": inline_refs(MediaDescription.model_json_schema())}


class BudgetExceeded(RuntimeError):
    pass


# ------------------------------------------------------------------------------------------------
# Inventory and frame plan (no API)
# ------------------------------------------------------------------------------------------------

def image_tokens(w: int, h: int) -> int:
    """Visual tokens for one image after downscaling to MAX_EDGE: ceil(w/28) * ceil(h/28)."""
    scale = min(1.0, MAX_EDGE / max(w, h)) if w and h else 1.0
    return math.ceil(w * scale / 28) * math.ceil(h * scale / 28)


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def prompt_sha() -> str:
    return hashlib.sha256(PROMPT.read_bytes() + json.dumps(TOOL, sort_keys=True).encode()).hexdigest()[:12]


def segment_boundaries() -> dict[str, set[int]]:
    """Every segment start/end (ms) measured on each video file, across all deliveries of ads that use it."""
    db = default_db()
    rows = db.q("""SELECT v.segment_start_ms, v.segment_end_ms, a.media_path
                   FROM vs.video_segment_metrics v
                   JOIN dr.delivery_report d ON d.delivery_id = v.delivery_id
                   JOIN ad.ads a ON a.ad_id = d.ad_id""")
    out: dict[str, set[int]] = {}
    for r in rows:
        vids = [p for p in media_paths(r["media_path"]) if p.lower().endswith(".mp4")]
        if vids:                         # segment times refer to the ad's (first) original video
            out.setdefault(vids[0], set()).update({r["segment_start_ms"], r["segment_end_ms"]})
    return out


def frame_times_ms(duration_s: float, boundaries: set[int]) -> list[int]:
    """Every segment boundary (they are what the planner cites), then a grid filling the gaps."""
    dur_ms = int(duration_s * 1000)
    fixed: list[int] = []
    for t in sorted(b for b in boundaries if 0 <= b < dur_ms) + [max(0, dur_ms - 100)]:
        if not fixed or t - fixed[-1] >= 50:          # only near-duplicate boundaries merge
            fixed.append(t)
    if len(fixed) > MAX_FRAMES:                       # rare: thin the boundaries evenly
        fixed = [fixed[round(i * (len(fixed) - 1) / (MAX_FRAMES - 1))] for i in range(MAX_FRAMES)]
    step = FRAME_STEP_S
    while True:
        grid = [int(i * step * 1000) for i in range(int(duration_s / step) + 1)]
        extra = [t for t in grid if t < dur_ms and all(abs(t - f) >= 250 for f in fixed)]
        if len(fixed) + len(extra) <= MAX_FRAMES:
            return sorted(fixed + extra)
        step *= 2


def inventory() -> list[dict]:
    db = default_db()
    paths = sorted({p for r in db.q("SELECT media_path FROM ad.ads") for p in media_paths(r["media_path"])})
    bounds = segment_boundaries()
    items = []
    for rel in paths:
        m = db.media_file(rel)
        f = DATASET / rel
        item: dict[str, Any] = {"path": rel, "kind": "video" if m.type == "mp4" else "image", "exists": f.is_file(),
                                "width": m.width, "height": m.height, "duration_s": m.duration_s}
        if item["kind"] == "video":
            times = frame_times_ms(m.duration_s or 0.0, bounds.get(rel, set()))
            item["frames_ms"] = times
            item["est_input_tokens"] = TEXT_OVERHEAD_TOKENS + len(times) * (image_tokens(m.width or 360, m.height or 640)
                                                                           + LABEL_TOKENS)
            item["est_output_tokens"] = 300 + 25 * len(times)
        else:
            item["est_input_tokens"] = TEXT_OVERHEAD_TOKENS + image_tokens(m.width or 600, m.height or 600)
            item["est_output_tokens"] = 350
        items.append(item)
    return items


def _max_tokens(item: dict) -> int:
    return MAX_TOKENS_VIDEO if item["kind"] == "video" else MAX_TOKENS


def cost(inp: int, out: int) -> float:
    return (inp * PRICES["input"] + out * PRICES["output"]) / 1e6


def load_cache() -> dict[str, dict]:
    return json.loads(DESCRIPTIONS.read_text(encoding="utf-8")) if DESCRIPTIONS.exists() else {}


def cached_ok(entry: dict | None, file_sha: str, psha: str) -> bool:
    if not (entry and entry.get("sha256") == file_sha and entry.get("model") == MODEL
            and entry.get("prompt_sha") == psha and entry.get("description")):
        return False
    try:                                     # a cached description that fails today's checks is described again
        d = MediaDescription.model_validate(entry["description"])
    except ValidationError:
        return False
    return not (entry.get("kind") == "video" and not d.timeline)


# ------------------------------------------------------------------------------------------------
# Frames and API calls
# ------------------------------------------------------------------------------------------------

def _jpeg_b64(img) -> str:
    import cv2
    h, w = img.shape[:2]
    s = min(1.0, MAX_EDGE / max(w, h))
    if s < 1.0:
        img = cv2.resize(img, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    ok, buf = cv2.imencode(".jpg", img, [int(cv2.IMWRITE_JPEG_QUALITY), 85])
    if not ok:
        raise RuntimeError("jpeg encode failed")
    return base64.b64encode(buf.tobytes()).decode()


def extract_frames(path: Path, times_ms: list[int]) -> list[tuple[int, str]]:
    import cv2
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        raise RuntimeError(f"cannot open video {path.name}")
    out = []
    try:
        for t in times_ms:
            for back in (0, 200, 500):            # seeks near the very end can fail; step back a little
                cap.set(cv2.CAP_PROP_POS_MSEC, max(0, t - back))
                ok, img = cap.read()
                if ok and img is not None:
                    if not out or out[-1][0] != max(0, t - back):
                        out.append((max(0, t - back), _jpeg_b64(img)))
                    break
    finally:
        cap.release()
    return out


def fmt_ts(ms: int) -> str:
    m, s = divmod(ms / 1000, 60)
    return f"{int(m):02d}:{s:04.1f}"


def build_content(item: dict) -> list[dict]:
    f = DATASET / item["path"]
    if item["kind"] == "image":
        data = base64.b64encode(f.read_bytes()).decode()
        mt = "image/png" if f.suffix.lower() == ".png" else "image/jpeg"
        return [{"type": "text", "text": f"Creative file: {f.name} (image, {item['width']}x{item['height']})."},
                {"type": "image", "source": {"type": "base64", "media_type": mt, "data": data}},
                {"type": "text", "text": "Call record_media_description."}]
    frames = extract_frames(f, item["frames_ms"])
    item["frames_sent_ms"] = [t for t, _ in frames]       # the timestamps actually shown to the model
    content: list[dict] = [{"type": "text", "text": f"Creative file: {f.name} (video, {item['duration_s']} s). "
                                                    f"{len(frames)} frames follow, each labelled with its timestamp."}]
    for t, b64 in frames:
        content.append({"type": "text", "text": f"Frame at {fmt_ts(t)} ({t} ms)"})
        content.append({"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": b64}})
    content.append({"type": "text", "text": "Call record_media_description."})
    return content


def make_client():
    import anthropic
    from backends import load_env_file
    load_env_file()
    return anthropic.Anthropic()


def check_model(client=None) -> bool:
    client = client or make_client()
    m = client.models.retrieve(MODEL)
    caps = m.capabilities                      # a typed object in anthropic 1.4; a dict in some SDK versions
    img = caps["image_input"] if isinstance(caps, dict) else getattr(caps, "image_input", None)
    supported = img.get("supported") if isinstance(img, dict) else getattr(img, "supported", None)
    return bool(supported)


def describe(client, item: dict) -> tuple[MediaDescription | None, list[dict], str | None]:
    """Up to two calls (one nudge if no valid tool call). Returns the description, usage lines, and an error."""
    system = PROMPT.read_text(encoding="utf-8")
    messages: list[dict] = [{"role": "user", "content": build_content(item)}]
    usages, err = [], None
    for attempt in (1, 2):
        t0 = time.monotonic()
        resp = client.messages.create(model=MODEL, max_tokens=_max_tokens(item), system=system, messages=messages,
                                      tools=[TOOL], tool_choice={"type": "auto"}, output_config={"effort": EFFORT})
        u = resp.usage
        usages.append({"input_tokens": u.input_tokens or 0, "output_tokens": u.output_tokens or 0,
                       "cache_creation_input_tokens": u.cache_creation_input_tokens or 0,
                       "cache_read_input_tokens": u.cache_read_input_tokens or 0, "stop_reason": resp.stop_reason,
                       "model": resp.model, "request_id": getattr(resp, "_request_id", None),
                       "latency_ms": int((time.monotonic() - t0) * 1000)})
        call = next((b for b in resp.content if b.type == "tool_use" and b.name == TOOL["name"]), None)
        if resp.stop_reason == "refusal":
            return None, usages, "refusal"
        if call is not None:
            raw_in = dict(call.input)
            fixed = salvage_leaked_fields(raw_in)
            if fixed is not None:
                try:                                   # accept a salvage only if it passes every check
                    d = MediaDescription.model_validate(fixed)
                    if not (item["kind"] == "video" and not d.timeline):
                        item["salvaged_markup"] = True
                        return d, usages, None
                except ValidationError:
                    pass
            try:
                d = MediaDescription.model_validate(raw_in)
                if item["kind"] == "video" and not d.timeline:
                    raise ValueError("a video needs a timeline: consecutive entries with start_s, end_s and what is "
                                     "shown, taken from the frame labels")
                return d, usages, None
            except (ValidationError, ValueError) as e:
                err = f"invalid description: {str(e)[:200]}"
                messages.append({"role": "assistant", "content": [b.model_dump(mode="json", exclude_none=True)
                                                                  for b in resp.content]})
                messages.append({"role": "user", "content": [{"type": "tool_result", "tool_use_id": call.id,
                                                              "is_error": True, "content": err}]})
                continue
        err = f"no tool call (stop_reason {resp.stop_reason})"
        if resp.stop_reason == "max_tokens":
            err += "; keep fields short and merge similar frames in the timeline"
        messages.append({"role": "assistant", "content": [b.model_dump(mode="json", exclude_none=True)
                                                          for b in resp.content if b.type != "tool_use"]
                         or [{"type": "text", "text": "(no text)"}]})
        messages.append({"role": "user", "content": "Call record_media_description with your description."
                         + (" Keep every field short and merge similar frames." if resp.stop_reason == "max_tokens"
                            else "")})
    return None, usages, err


def run_pass(max_usd: float, limit: int | None = None, only: list[str] | None = None, client=None) -> dict:
    items = [i for i in inventory() if i["exists"] and (not only or i["path"] in only)]
    cache, psha = load_cache(), prompt_sha()
    todo = [i for i in items if not cached_ok(cache.get(i["path"]), sha256(DATASET / i["path"]), psha)]
    if limit is not None:
        todo = todo[:limit]
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    client = client or make_client()
    spent, done, failed = 0.0, [], []
    for item in todo:
        worst = cost(int(item["est_input_tokens"] * 1.5), _max_tokens(item)) * 2   # two attempts, 50% input margin
        if spent + worst > max_usd:
            raise BudgetExceeded(f"stopping before {item['path']}: spent ${spent:.4f}, this call could cost up to "
                                 f"${worst:.4f}, cap ${max_usd:.2f}. {len(done)} described, "
                                 f"{len(todo) - len(done) - len(failed)} left.")
        desc, usages, err = describe(client, item)
        for u in usages:
            spent += cost(u["input_tokens"] + u["cache_creation_input_tokens"] + u["cache_read_input_tokens"],
                          u["output_tokens"])
            with open(USAGE, "a", encoding="utf-8", newline="\n") as fh:
                fh.write(json.dumps({"run_id": "media_pass", "backend": "api", "case_id": item["path"],
                                     "step": "VISION", **u}) + "\n")
        if desc is None:
            failed.append({"path": item["path"], "error": err})
            print(f"FAILED {item['path']}: {err}", flush=True)
            continue
        cache[item["path"]] = {"path": item["path"], "kind": item["kind"], "sha256": sha256(DATASET / item["path"]),
                               "model": MODEL, "prompt_sha": psha, "width": item["width"], "height": item["height"],
                               "duration_s": item["duration_s"],
                               "frames_ms": item.get("frames_sent_ms", item.get("frames_ms")),
                               "description": desc.model_dump(),
                               **({"salvaged_markup": True} if item.get("salvaged_markup") else {})}
        DESCRIPTIONS.write_text(json.dumps(cache, indent=1, ensure_ascii=False), encoding="utf-8", newline="\n")
        done.append(item["path"])
        print(f"ok {item['path']} (spent so far ${spent:.4f})", flush=True)
    return {"described": len(done), "failed": failed, "spent_usd": round(spent, 4), "cached_total": len(cache),
            "files_total": len(items)}


def dry_run() -> dict:
    items = inventory()
    cache, psha = load_cache(), prompt_sha()
    todo = [i for i in items if i["exists"] and not cached_ok(cache.get(i["path"]), sha256(DATASET / i["path"]), psha)]
    inp = sum(i["est_input_tokens"] for i in todo)
    out = sum(i["est_output_tokens"] for i in todo)
    worst = sum(cost(int(i["est_input_tokens"] * 1.5), _max_tokens(i)) * 2 for i in todo)
    vids = [i for i in todo if i["kind"] == "video"]
    return {"model": MODEL, "files": len(items), "missing_files": sum(not i["exists"] for i in items),
            "to_describe": len(todo), "images": len(todo) - len(vids), "videos": len(vids),
            "video_frames": sum(len(i["frames_ms"]) for i in vids),
            "max_frames_in_one_video": max((len(i["frames_ms"]) for i in vids), default=0),
            "est_input_tokens": inp, "est_output_tokens": out, "est_cost_usd": round(cost(inp, out), 4),
            "worst_case_cost_usd": round(worst, 4)}


def media_section(ad_paths: dict[str, list[str]], cache: dict | None = None) -> str | None:
    """Text block for the S3 message (and the judge): the cached description of each ad's media, in order."""
    cache = cache if cache is not None else load_cache()
    parts = []
    for ad_id, paths in ad_paths.items():
        descs = [(p, cache[p]["description"]) for p in paths if p in cache]
        if descs:
            parts.append({"ad_id": ad_id, "files": [{"path": p, "kind": cache[p]["kind"], **d} for p, d in descs]})
    if not parts:
        return None
    return ("# Creative content (one-time vision pass over the media files: frames sampled about once per second "
            "plus every video-segment boundary; no audio). Timeline times are seconds from the start of the original "
            "video, the same clock as the video segments.\n"
            + json.dumps(parts, ensure_ascii=False, separators=(",", ":")))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--check", action="store_true")
    ap.add_argument("--max-usd", type=float, default=None, help="hard spending cap for this invocation (required)")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--files", help="comma-separated media paths")
    a = ap.parse_args(argv)
    if a.dry_run:
        print(json.dumps(dry_run(), indent=1))
        return
    if a.check:
        print(f"{MODEL} image input supported: {check_model()}")
        return
    if a.max_usd is None:
        ap.error("--max-usd is required for a paid run (try --dry-run first)")
    if not check_model():
        sys.exit(f"{MODEL} does not report image input support; nothing sent.")
    try:
        r = run_pass(a.max_usd, a.limit, [x.strip() for x in a.files.split(",")] if a.files else None)
    except BudgetExceeded as e:
        sys.exit(f"BUDGET STOP: {e}")
    print(json.dumps(r, indent=1))


if __name__ == "__main__":
    main()
