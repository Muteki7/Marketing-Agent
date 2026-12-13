"""Pydantic models shared by every module. Imports nothing from the project (build_approach §2).

Groups:
  * CaseFile and its parts: the code-built evidence for one case (S1).
  * CaseContext: the per-case ID sets every tool handler and validator receives (D3, D4).
  * Interpretation: the S2 output, checked by G2 through validation context.
  * FinalPlan and its parts: the output-column models, mirroring dataset/output_json.md (§7.1).
  * Tool argument and result models.
"""
from __future__ import annotations

import json
import re
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationInfo, field_validator, model_validator

Status = Literal["confirmed", "pending", "unavailable", "partial_window", "projected"]
Operator = Literal["<=", ">="]
Objective = Literal["cost_per_outcome", "net_value", "max_confirmed_outcomes"]

OUTPUT_COLUMNS = [
    "case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
    "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale",
]
JSON_COLUMNS = {
    "allocations_json": "allocations",
    "decision_metrics_json": "decision_metrics",
    "creative_recommendations_json": "creative_recommendations",
    "comparisons_json": "comparisons",
    "evidence_refs_json": "evidence_refs",
}


# --------------------------------------------------------------------------------------------
# Case file (S1). Built by db.build_case_file; every row keeps its primary key.
# --------------------------------------------------------------------------------------------

class Request(BaseModel):
    case_id: str
    campaign_id: str
    question: str
    as_of: str
    decision_deadline: str
    budget_usd: float
    objective: Objective
    success_event: str
    outcome_value_usd: float | None = None
    incentive_cost_usd: float | None = None
    secondary_metric: str
    secondary_operator: Operator
    secondary_limit_pct: float
    request_set: Literal["scored", "sample"]


class Brief(BaseModel):
    campaign_id: str
    file: str
    total_budget_usd: float | None
    testing_allowance_usd: float | None
    text: str


class ScopeInfo(BaseModel):
    scope_id: str
    eligible: bool
    max_spend_usd: float | None
    status: Literal["open", "closed", "ineligible"]
    room_usd: float | None                 # additional spend allowed; None for ineligible scopes
    room_source: str | None                # "scope cap" | "brief total budget (D10)" | None
    ineligible_reason_hint: str | None
    country: str | None = None
    region: str | None = None
    audience: str | None = None
    platform: str | None = None
    channel: str | None = None
    device: str | None = None
    os: str | None = None
    language: str | None = None
    age_band: str | None = None


class OutcomeSnapshot(BaseModel):
    """Latest visible stage='outcome' snapshot(s) for success_event, pooled over a pair's deliveries."""
    report_ids: list[str]
    count: int | None                      # None unless every delivery has a confirmed count
    status: Literal["confirmed", "pending", "unavailable"]
    settles_on: str | None = None
    settles_by_deadline: bool | None = None
    measurement_definition: str | None = None


class SecondarySnapshot(BaseModel):
    report_ids: list[str]
    numerator: int | None
    denominator: int | None
    value_pct: float | None
    status: Literal["confirmed", "pending", "unavailable"]
    meets_limit: bool | None
    window_days: int | None = None
    settles_on: str | None = None
    settles_by_deadline: bool | None = None


class MetricValue(BaseModel):
    name: str
    value: int | float | None
    unit: str
    status: Literal["confirmed", "pending", "unavailable"]


class AdLimitInForce(BaseModel):
    limit_id: str
    max_spend_usd: float | None
    remaining_capacity: int | None
    effective_on: str
    reported_on: str
    reason: str
    flags: list[str]
    versions_visible: int                  # versions with reported_on <= as_of
    versions_total: int


class Candidate(BaseModel):
    """One delivered (ad, scope) pair in an eligible scope of the case."""
    ad_id: str
    scope_id: str
    delivery_ids: list[str]
    impressions: int
    clicks: int
    video_starts: int | None
    spend_usd: float
    outcome: OutcomeSnapshot
    secondary: SecondarySnapshot
    value_per_outcome_usd: float | None = None      # net_value only
    value_source: str | None = None                 # "csv" | "ad-limit reason <id>" | "question (S2)" | None
    primary: MetricValue
    ad_limit: AdLimitInForce | None
    pair_cap_usd: float | None                       # min(scope room, ad-limit in force)
    proven: bool                                     # P3: confirmed primary and confirmed passing secondary
    blocks: list[str]                                # why it can't be funded, empty if fundable


class OtherDelivery(BaseModel):
    """A delivery in an ineligible scope of this case: evidence only, never bookable."""
    delivery_id: str
    ad_id: str
    scope_id: str
    spend_usd: float
    outcome_report_id: str | None
    outcome_count: int | None
    outcome_status: str
    secondary_report_id: str | None
    secondary_value_pct: float | None
    secondary_status: str


class MediaFile(BaseModel):
    path: str
    name: str
    type: str
    size_bytes: int | None = None
    width: int | None = None
    height: int | None = None
    duration_s: float | None = None


class AdInfo(BaseModel):
    ad_id: str
    ad_source: Literal["campaign", "peer"]
    brand: str | None
    cta: str | None
    ad_copy: str | None
    media_kind: Literal["text", "image", "carousel", "video"]
    media: list[MediaFile]


class PeerDelivery(BaseModel):
    delivery_id: str
    ad_id: str
    scope_id: str
    region: str | None
    audience: str | None
    spend_usd: float
    impressions: int
    clicks: int
    outcomes: list[dict[str, Any]]                   # latest visible stage='outcome' rows, any event


class ArmSummary(BaseModel):
    arm_id: str
    delivery_ids: list[str]                          # eligible deliveries only (D9)
    excluded_delivery_ids: list[str]                 # ineligible or outside the case, never pooled
    ad_ids: list[str]
    scope_ids: list[str]
    spend_usd: float
    outcome_report_ids: list[str]
    outcomes: int | None
    outcome_status: str
    primary: MetricValue
    secondary_report_ids: list[str]
    numerator: int | None
    denominator: int | None
    secondary_value_pct: float | None
    secondary_status: str
    meets_limit: bool | None
    assignment_method: str
    changed_element: str
    held_fixed: str


class Comparison(BaseModel):
    comparison_id: str
    reported_on: str
    arms: list[ArmSummary]
    arm_unbalanced_after_eligibility_filter: bool


class VideoAvailability(BaseModel):
    delivery_id: str
    ad_id: str
    segment_report_ids: list[str]
    video_duration_s: float | None


class CaseFile(BaseModel):
    request: Request
    brief: Brief
    scopes: list[ScopeInfo]
    candidates: list[Candidate]
    other_deliveries: list[OtherDelivery]
    ads: list[AdInfo]
    peer_deliveries: list[PeerDelivery]
    comparisons: list[Comparison]
    video: list[VideoAvailability]
    reason_texts: dict[str, str]                     # limit_id -> reason, every visible version
    limit_pairs: dict[str, str]                      # limit_id -> "ad_id@scope_id", every visible version
    notes: list[str]

    def candidate(self, ad_id: str, scope_id: str) -> Candidate | None:
        for c in self.candidates:
            if c.ad_id == ad_id and c.scope_id == scope_id:
                return c
        return None

    def scope(self, scope_id: str) -> ScopeInfo | None:
        return next((s for s in self.scopes if s.scope_id == scope_id), None)


# --------------------------------------------------------------------------------------------
# Case context (D3, D4): bound per case, never supplied by the model.
# --------------------------------------------------------------------------------------------

class CaseContext(BaseModel):
    model_config = ConfigDict(frozen=True, arbitrary_types_allowed=True)

    case_id: str
    campaign_id: str
    as_of: str
    decision_deadline: str
    budget_usd: float
    scope_ids: frozenset[str]
    eligible_scope_ids: frozenset[str]
    delivery_ids: frozenset[str]                     # every delivery in the case's scopes
    eligible_delivery_ids: frozenset[str]
    peer_ad_ids: frozenset[str]
    peer_delivery_ids: frozenset[str]
    ad_ids: frozenset[str]                           # campaign ads in the case plus the campaign's peer ads
    limit_ids: frozenset[str]                        # visible ad-limit versions of the case's pairs
    report_ids: frozenset[str]                       # visible outcome and secondary reports of case/peer deliveries
    comparison_ids: frozenset[str]
    segment_ids: frozenset[str]
    candidate_pairs: frozenset[tuple[str, str]]
    case_file: CaseFile
    interpretation: "Interpretation | None" = None

    @property
    def all_delivery_ids(self) -> frozenset[str]:
        return self.delivery_ids | self.peer_delivery_ids

    def source_texts(self) -> dict[str, str]:
        """Texts S2 may quote, keyed by where they come from."""
        out = {"question": self.case_file.request.question, "brief": self.case_file.brief.text}
        out.update({f"reason:{k}": v for k, v in self.case_file.reason_texts.items()})
        return out


def _case(info: ValidationInfo) -> CaseContext:
    ctx = (info.context or {}).get("case")
    if ctx is None:
        raise ValueError("internal: no case context")
    return ctx


def _listing(ids, limit: int = 30) -> str:
    s = sorted(ids)
    return ", ".join(s[:limit]) + (" ..." if len(s) > limit else "")


# --------------------------------------------------------------------------------------------
# Interpretation (S2) and gate G2.
# --------------------------------------------------------------------------------------------

_NUM_RE = re.compile(r"\d[\d,]*(?:\.\d+)?")


def _numbers_in(text: str) -> set[float]:
    return {float(m.replace(",", "")) for m in _NUM_RE.findall(text)}


def _check_quote(quote: str, info: ValidationInfo) -> str:
    ctx = _case(info)
    if not any(quote in t for t in ctx.source_texts().values()):
        raise ValueError("quote is not an exact substring of the question, the brief or an ad-limit reason; "
                         "copy the words exactly")
    return quote


def _check_number(value: float, quote: str, what: str) -> None:
    if value is not None and float(value) not in _numbers_in(quote):
        raise ValueError(f"{what} {value} does not appear in its quote")


class StatedValue(BaseModel):
    """A value per qualifying outcome stated for one ad (net_value requests)."""
    ad_id: str
    usd: float
    quote: str

    @field_validator("ad_id")
    @classmethod
    def ad_in_case(cls, v: str, info: ValidationInfo) -> str:
        ctx = _case(info)
        if v not in ctx.ad_ids:
            raise ValueError(f"{v} is not an ad of this case. Valid: {_listing(ctx.ad_ids)}")
        return v

    @field_validator("quote")
    @classmethod
    def quote_in_source(cls, v: str, info: ValidationInfo) -> str:
        return _check_quote(v, info)

    @model_validator(mode="after")
    def number_in_quote(self):
        _check_number(self.usd, self.quote, "usd")
        return self


class TestPrice(BaseModel):
    item: str = Field(description="what the price is for, e.g. 'media per arm', 'readout setup fee'")
    usd: float
    per_arm: bool
    quote: str

    @field_validator("quote")
    @classmethod
    def quote_in_source(cls, v: str, info: ValidationInfo) -> str:
        return _check_quote(v, info)

    @model_validator(mode="after")
    def number_in_quote(self):
        _check_number(self.usd, self.quote, "usd")
        return self


class HardStop(BaseModel):
    limit_id: str
    quote: str

    @field_validator("limit_id")
    @classmethod
    def limit_in_case(cls, v: str, info: ValidationInfo) -> str:
        ctx = _case(info)
        if v not in ctx.limit_ids:
            raise ValueError(f"{v} is not a visible ad-limit of this case. Valid: {_listing(ctx.limit_ids)}")
        return v

    @field_validator("quote")
    @classmethod
    def quote_in_source(cls, v: str, info: ValidationInfo) -> str:
        return _check_quote(v, info)


class Interpretation(BaseModel):
    asks: list[Literal["fund", "test", "creative_edit", "new_creative"]]
    test_quote: str | None = Field(default=None, description="when asks includes test: the exact words of the "
                                   "question that ask for a test; without them, test is dropped")
    stated_values: list[StatedValue] = Field(default_factory=list)
    test_prices: list[TestPrice] = Field(default_factory=list)
    test_result_needed_by: str | None = Field(default=None, description="ISO date YYYY-MM-DD, or null")
    test_result_needed_by_quote: str | None = None
    hard_stops: list[HardStop] = Field(default_factory=list)
    notes: str = ""

    @field_validator("test_result_needed_by")
    @classmethod
    def iso_date(cls, v):
        if v is not None and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
            raise ValueError("use an ISO date YYYY-MM-DD or null")
        return v

    @field_validator("test_result_needed_by_quote")
    @classmethod
    def date_quote_in_source(cls, v, info: ValidationInfo):
        return v if v is None else _check_quote(v, info)

    @model_validator(mode="after")
    def test_needs_a_question_quote(self, info: ValidationInfo):
        """E10 finding 2: S2 added 'test' to asks for requests that ask for none. Keep it only when the question's
        own words ask for a test."""
        ctx = (info.context or {}).get("case")
        if ctx is not None and "test" in self.asks:
            q = self.test_quote
            if not q or q not in ctx.case_file.request.question:
                self.asks = [a for a in self.asks if a != "test"] or ["fund"]
        return self


CaseContext.model_rebuild()


# --------------------------------------------------------------------------------------------
# FinalPlan (§7.1): mirrors dataset/output_json.md. Optional fields are dumped only when set
# (model_dump(exclude_unset=True)), so a plan round-trips without gaining null keys.
# --------------------------------------------------------------------------------------------

class ScopeRef(BaseModel):
    scope_id: str


class Allocation(BaseModel):
    ad_variant_id: str
    scope: ScopeRef
    allocation_usd: int | float


class PrimaryMetric(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: str
    value: int | float | None
    unit: str
    status: Status


class SecondaryMetric(BaseModel):
    model_config = ConfigDict(extra="allow")
    name: str
    value: int | float | None
    unit: str
    status: Status
    operator: Operator
    limit: int | float
    meets_limit: bool | None
    numerator: int | None = None
    denominator: int | None = None


class DecisionMetric(BaseModel):
    model_config = ConfigDict(extra="allow")
    ad_variant_id: str
    scope: ScopeRef
    primary: PrimaryMetric
    secondary: SecondaryMetric
    spend_usd: int | float | None = None
    qualifying_outcomes: int | None = None


class CreativeRecommendation(BaseModel):
    model_config = ConfigDict(extra="allow")
    ad_variant_id: str | None
    element: str
    proposed_change: str
    reference: str | None = None
    reason: str | None = None
    source_id: str | None = None


class ComparisonEntry(BaseModel):
    model_config = ConfigDict(extra="allow")
    status: Literal["analyzed", "proposed"]
    comparison_id: str | None
    arms: list[str] = Field(description="analyzed: the bare arm IDs from the case file, e.g. ['arm_01', 'arm_02'] "
                                        "(describe arms in finding); proposed: short arm names")
    varied: list[str]
    held_fixed: list[str]
    finding: str | None = None
    decision_rule: str | None = None
    estimated_cost_usd: int | float | None = None
    available_for_test_usd: int | float | None = None
    fits_budget: bool | None = None
    fits_deadline: bool | None = None


class EvidenceRef(BaseModel):
    source_id: str
    detail: str


class PlanBody(BaseModel):
    """What the model writes in submit_plan (D13): every output field except allocations and
    unallocated_budget_usd, which code computes (policy.allocate) and merges in (policy.complete_plan).
    Extra keys such as an allocation the model sends anyway are ignored."""
    decision_metrics: list[DecisionMetric]
    creative_recommendations: list[CreativeRecommendation]
    comparisons: list[ComparisonEntry]
    evidence_refs: list[EvidenceRef]
    rationale: str


class FinalPlan(BaseModel):
    allocations: list[Allocation]
    unallocated_budget_usd: int | float
    decision_metrics: list[DecisionMetric]
    creative_recommendations: list[CreativeRecommendation]
    comparisons: list[ComparisonEntry]
    evidence_refs: list[EvidenceRef]
    rationale: str

    @classmethod
    def from_csv_row(cls, row: dict[str, str]) -> "FinalPlan":
        data: dict[str, Any] = {attr: json.loads(row[col]) for col, attr in JSON_COLUMNS.items()}
        data["unallocated_budget_usd"] = json.loads(row["unallocated_budget_usd"])
        data["rationale"] = row["rationale"]
        return cls.model_validate(data)

    def to_csv_row(self, case_id: str) -> dict[str, str]:
        """S4: compact single-line JSON per column; pending values stay null, measured zeros stay 0."""
        dumped = self.model_dump(mode="json", exclude_unset=True)
        row = {"case_id": case_id}
        for col, attr in JSON_COLUMNS.items():
            row[col] = json.dumps(dumped.get(attr, []), separators=(",", ":"), ensure_ascii=False)
        row["unallocated_budget_usd"] = json.dumps(dumped["unallocated_budget_usd"])
        row["rationale"] = " ".join(self.rationale.split())   # single line
        return {c: row[c] for c in OUTPUT_COLUMNS}


# --------------------------------------------------------------------------------------------
# Tool arguments (flat; IDs checked against the case, D4) and results.
# --------------------------------------------------------------------------------------------

class DeliveryArgs(BaseModel):
    delivery_id: str = Field(description="a delivery_id from the case file (client or peer)")

    @field_validator("delivery_id")
    @classmethod
    def belongs_to_case(cls, v: str, info: ValidationInfo) -> str:
        ctx = _case(info)
        if v not in ctx.all_delivery_ids:
            raise ValueError(f"{v} is not a delivery of this case. Valid: {_listing(ctx.all_delivery_ids)}")
        return v


class AdLimitArgs(BaseModel):
    ad_id: str
    scope_id: str

    @field_validator("ad_id")
    @classmethod
    def ad_in_case(cls, v: str, info: ValidationInfo) -> str:
        ctx = _case(info)
        if v not in ctx.ad_ids:
            raise ValueError(f"{v} is not an ad of this case. Valid: {_listing(ctx.ad_ids)}")
        return v

    @field_validator("scope_id")
    @classmethod
    def scope_in_case(cls, v: str, info: ValidationInfo) -> str:
        ctx = _case(info)
        if v not in ctx.scope_ids:
            raise ValueError(f"{v} is not a scope of this case. Valid: {_listing(ctx.scope_ids)}")
        return v


class ComparisonArgs(BaseModel):
    comparison_id: str

    @field_validator("comparison_id")
    @classmethod
    def comparison_in_case(cls, v: str, info: ValidationInfo) -> str:
        ctx = _case(info)
        if v not in ctx.comparison_ids:
            valid = _listing(ctx.comparison_ids) or "none (this case has no completed comparison)"
            raise ValueError(f"{v} is not a comparison touching this case. Valid: {valid}")
        return v


class AdArgs(BaseModel):
    ad_id: str

    @field_validator("ad_id")
    @classmethod
    def ad_in_case(cls, v: str, info: ValidationInfo) -> str:
        ctx = _case(info)
        if v not in ctx.ad_ids:
            raise ValueError(f"{v} is not an ad of this case. Valid: {_listing(ctx.ad_ids)}")
        return v


class OutcomeRow(BaseModel):
    report_id: str
    event: str
    stage: str
    count: int | None
    reported_on: str
    settles_on: str | None
    measurement_definition: str | None
    is_primary_event: bool
    is_latest_for_event: bool


class OutcomeHistory(BaseModel):
    delivery_id: str
    note: str
    snapshots: list[OutcomeRow]


class AdLimitVersion(BaseModel):
    limit_id: str
    max_spend_usd: float | None
    remaining_capacity: int | None
    effective_on: str
    reported_on: str
    in_force: bool
    effective_after_as_of: bool
    reason: str
    flags: list[str]


class AdLimitDetail(BaseModel):
    ad_id: str
    scope_id: str
    rule: str
    versions: list[AdLimitVersion]
    in_force_limit_id: str | None


class Segment(BaseModel):
    segment_report_id: str
    start_ms: int
    end_ms: int
    window: str
    playbacks_at_start: int
    playbacks_at_end: int
    cta_clicks: int
    cta_clicks_per_100_playbacks: float | None
    reported_on: str


class VideoSegments(BaseModel):
    delivery_id: str
    ad_id: str
    video_path: str | None
    video_duration_s: float | None
    note: str
    segments: list[Segment]


class MediaInfo(BaseModel):
    ad_id: str
    media_kind: str
    files: list[MediaFile]


class SubmitResult(BaseModel):
    accepted: bool
