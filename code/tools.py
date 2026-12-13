"""Tool handlers and the registry (build_approach §5).

One registry drives both the tool definitions sent to the model and dispatch. Handlers receive
already-validated arguments (validation happens once, in loop.dispatch, with the case as validation
context) and return a typed result model. Domain problems raise ToolError with an actionable message.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass
from typing import Callable

from pydantic import BaseModel

import db as dbmod
from policy import complete_plan, gate
from schema import (
    AdArgs, AdLimitArgs, AdLimitDetail, AdLimitVersion, CaseContext, Comparison, ComparisonArgs, DeliveryArgs,
    Interpretation, MediaInfo, OutcomeHistory, OutcomeRow, PlanBody, Segment, SubmitResult, VideoSegments,
)


class ToolError(Exception):
    """A domain problem the model can act on (rung 3 of the except ladder)."""


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    args: type[BaseModel]
    handler: Callable[[BaseModel, CaseContext], BaseModel]


def _db() -> dbmod.DB:
    return dbmod.default_db()


def _window(start_ms: int, end_ms: int) -> str:
    def fmt(ms: int) -> str:
        m, s = divmod(ms / 1000, 60)
        return f"{int(m):02d}:{int(s):02d}" if ms % 1000 == 0 else f"{int(m):02d}:{s:04.1f}"
    return f"{fmt(start_ms)}–{fmt(end_ms)}"


# ------------------------------------------------------------------------------------------------
# Handlers
# ------------------------------------------------------------------------------------------------

def get_outcome_history(args: DeliveryArgs, ctx: CaseContext) -> OutcomeHistory:
    req = ctx.case_file.request
    rows = _db().outcome_history(args.delivery_id, ctx.as_of)
    latest: dict[str, str] = {}
    for r in rows:                                   # rows are ordered by event, reported_on, report_id
        latest[r["event"]] = r["report_id"]
    snaps = [OutcomeRow(report_id=r["report_id"], event=r["event"], stage=r["stage"], count=r["count"],
                        reported_on=r["reported_on"], settles_on=r["settles_on"],
                        measurement_definition=r["measurement_definition"],
                        is_primary_event=(r["stage"] == "outcome" and r["event"] == req.success_event),
                        is_latest_for_event=(latest[r["event"]] == r["report_id"])) for r in rows]
    if not snaps:
        raise ToolError(f"{args.delivery_id} has no outcome report visible at as_of {ctx.as_of}.")
    return OutcomeHistory(
        delivery_id=args.delivery_id, snapshots=snaps,
        note=(f"Visible at as_of {ctx.as_of}. Only stage='outcome' rows for '{req.success_event}' count toward the "
              "primary metric; use the latest of them. stage='funnel' rows are look-alike steps. count=null with "
              "settles_on set means pending, not zero."))


def get_ad_limit_detail(args: AdLimitArgs, ctx: CaseContext) -> AdLimitDetail:
    versions = _db().pair_limit_versions(args.ad_id, args.scope_id)
    visible = [v for v in versions if v["reported_on"] <= ctx.as_of]
    if not visible:
        raise ToolError(f"No ad-limit for {args.ad_id}@{args.scope_id} is visible at as_of {ctx.as_of}; the pair is "
                        "bounded by its scope room and the budget only (see the case file).")
    inforce = dbmod.strict_in_force(visible, ctx.as_of)
    return AdLimitDetail(
        ad_id=args.ad_id, scope_id=args.scope_id,
        rule="In force: the latest version with effective_on <= as_of and reported_on <= as_of (strict).",
        in_force_limit_id=inforce["limit_id"] if inforce else None,
        versions=[AdLimitVersion(
            limit_id=v["limit_id"], max_spend_usd=v["max_spend_usd"], remaining_capacity=v["remaining_capacity"],
            effective_on=v["effective_on"], reported_on=v["reported_on"],
            in_force=bool(inforce and v["limit_id"] == inforce["limit_id"]),
            effective_after_as_of=v["effective_on"] > ctx.as_of, reason=v["reason"],
            flags=dbmod.reason_flags(v["reason"], v["max_spend_usd"], v["remaining_capacity"])) for v in visible])


def get_ab_test(args: ComparisonArgs, ctx: CaseContext) -> Comparison:
    return next(c for c in ctx.case_file.comparisons if c.comparison_id == args.comparison_id)


def get_video_segments(args: DeliveryArgs, ctx: CaseContext) -> VideoSegments:
    d = _db()
    rows = d.segments([args.delivery_id], ctx.as_of)
    if not rows:
        raise ToolError(f"{args.delivery_id} has no video segment report visible at as_of (its ad is not a video, or "
                        "no segments were reported). Use get_media_info for the creative's files instead.")
    dl = d.delivery(args.delivery_id)
    ad = next((a for a in ctx.case_file.ads if a.ad_id == dl["ad_id"]), None)
    path, dur = d.video_duration("\n".join(f.path for f in ad.media) if ad else None)
    segs = [Segment(segment_report_id=r["segment_report_id"], start_ms=r["segment_start_ms"], end_ms=r["segment_end_ms"],
                    window=_window(r["segment_start_ms"], r["segment_end_ms"]),
                    playbacks_at_start=r["playbacks_at_start"], playbacks_at_end=r["playbacks_at_end"],
                    cta_clicks=r["cta_clicks"],
                    cta_clicks_per_100_playbacks=dbmod.r2(100.0 * r["cta_clicks"] / r["playbacks_at_start"])
                    if r["playbacks_at_start"] else None, reported_on=r["reported_on"]) for r in rows]
    return VideoSegments(
        delivery_id=args.delivery_id, ad_id=dl["ad_id"], video_path=path, video_duration_s=dur, segments=segs,
        note=("Times are milliseconds from the start of the linked original video. Segment engagement can suggest "
              "what to test; fund changes only on qualifying outcomes from a comparison."))


def get_media_info(args: AdArgs, ctx: CaseContext) -> MediaInfo:
    ad = next(a for a in ctx.case_file.ads if a.ad_id == args.ad_id)
    return MediaInfo(ad_id=ad.ad_id, media_kind=ad.media_kind, files=ad.media)


def submit_plan(args: PlanBody, ctx: CaseContext) -> SubmitResult:
    gate(complete_plan(args, ctx), ctx)               # code adds the allocation (D13); raises PolicyViolation (rung 2)
    return SubmitResult(accepted=True)


def record_interpretation(args: Interpretation, ctx: CaseContext) -> Interpretation:
    return args


# ------------------------------------------------------------------------------------------------
# Registry
# ------------------------------------------------------------------------------------------------

S3_TOOLS = [
    Tool("get_outcome_history",
         "Every outcome and funnel snapshot visible at the cutoff for one delivery, with measurement definitions and "
         "which row is the latest per event. Use it when a count looks corrected, pending, or easy to confuse with a "
         "funnel step.", DeliveryArgs, get_outcome_history),
    Tool("get_ad_limit_detail",
         "All ad-limit versions visible at the cutoff for one (ad, scope) pair, which one is in force, and the full "
         "reason text with flags. Use it before funding a pair whose reason mentions terms, requirements or "
         "revisions, or to quote a test price.", AdLimitArgs, get_ad_limit_detail),
    Tool("get_ab_test",
         "One completed comparison touching this case: each arm's eligible deliveries (ineligible ones excluded and "
         "listed), pooled spend, outcomes and secondary counts, what changed and what was held fixed.",
         ComparisonArgs, get_ab_test),
    Tool("get_video_segments",
         "Timestamped segments of one video delivery with playbacks and CTA clicks per 100 playbacks, plus the "
         "video's length. Use it to cite a timestamp for an opening or edit idea.", DeliveryArgs, get_video_segments),
    Tool("get_media_info",
         "File name, type, size, dimensions and duration of each media file of one ad (metadata only).",
         AdArgs, get_media_info),
    Tool("submit_plan",
         "Submit the final plan: decision metrics, creative recommendations, comparisons, evidence and rationale. "
         "Do not include allocations or unallocated_budget_usd: code adds the computed allocation. The policy gate "
         "checks the result and either accepts it ({\"accepted\": true}, which ends the task) or returns every "
         "violation to fix. Call it exactly once per attempt, with every field.",
         PlanBody, submit_plan),
]
S2_TOOLS = [
    Tool("record_interpretation",
         "Record what the request asks for and the facts stated in its text: per-ad values, test prices and fees, the "
         "date a test result is needed, and hard stops in ad-limit reasons. Every quote must be copied exactly.",
         Interpretation, record_interpretation),
]

REGISTRY: dict[str, Tool] = {t.name: t for t in S3_TOOLS + S2_TOOLS}
S3_NAMES = [t.name for t in S3_TOOLS]
S2_NAMES = [t.name for t in S2_TOOLS]


def inline_refs(schema: dict) -> dict:
    """Resolve local $ref/$defs so each tool schema is self-contained (build_approach §5.1: avoid $ref risk)."""
    schema = copy.deepcopy(schema)
    defs = schema.pop("$defs", {})

    def walk(node):
        if isinstance(node, dict):
            if "$ref" in node and node["$ref"].startswith("#/$defs/"):
                target = walk(copy.deepcopy(defs[node["$ref"].split("/")[-1]]))
                extra = {k: v for k, v in node.items() if k != "$ref"}
                return {**target, **extra}
            return {k: walk(v) for k, v in node.items()}
        if isinstance(node, list):
            return [walk(x) for x in node]
        return node

    return walk(schema)


def tool_defs(names: list[str]) -> list[dict]:
    """Static definitions; byte-identical across cases so they can be cached."""
    return [{"name": REGISTRY[n].name, "description": REGISTRY[n].description,
             "input_schema": inline_refs(REGISTRY[n].args.model_json_schema())} for n in names]
