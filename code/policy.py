"""Gate G3 (build_approach §7.2): the model proposes a FinalPlan; this code checks its meaning.

allocate(ctx) -> AllocationResult            rule R1 (D13): the allocation code computes; the model never writes it
complete_plan(body, ctx) -> FinalPlan         the model's PlanBody plus the code allocation
check_plan(plan, ctx) -> list[Violation]      P1-P9, each with the pair, the value found and the value allowed
gate(plan, ctx)                               raises PolicyViolation when check_plan finds anything
repair(plan, ctx) -> (plan, changes)          deterministic fixes after the retry is used up (§7.3)
fallback_row(ctx, reason) -> FinalPlan        D8 (amended): code allocation, metrics and citations; failure stated
code_metric(candidate, request)               the code-computed decision_metrics row for a pair
"""
from __future__ import annotations

import itertools
import math
import re
from collections import defaultdict
from dataclasses import dataclass, field

from pydantic import BaseModel

from schema import (
    Allocation, CaseContext, Candidate, ComparisonEntry, CreativeRecommendation, DecisionMetric, EvidenceRef,
    FinalPlan, PlanBody, PrimaryMetric, Request, ScopeRef, SecondaryMetric,
)

P6_TOLERANCE = 0.0       # E2: exact after 2-decimal round-half-to-even (db.r2); 476/476 reference values match
MONEY_TOLERANCE = 0.01
ID_RE = re.compile(r"^([a-z][a-z\-]*)_\d+$")


class Violation(BaseModel):
    check: str          # P1..P9
    where: str          # pair, field or citation
    found: str
    allowed: str

    def line(self) -> str:
        return f"{self.check} {self.where}: found {self.found}; allowed {self.allowed}"


class PolicyViolation(Exception):
    def __init__(self, violations: list[Violation]):
        super().__init__(f"{len(violations)} policy violations")
        self.violations = violations

    def for_model(self) -> str:
        head = "submit_plan rejected by the policy gate. Fix every line below and call submit_plan again:"
        return "\n".join([head] + [f"- {v.line()}" for v in self.violations[:25]]
                         + ([f"- ... and {len(self.violations) - 25} more"] if len(self.violations) > 25 else []))


def _num(x) -> str:
    return "null" if x is None else (f"{x:g}" if isinstance(x, (int, float)) and not isinstance(x, bool) else str(x))


def _clean(x: float):
    x = round(x + 0.0, 2)
    return int(x) if float(x).is_integer() else x


def _pair(ad: str, scope: str) -> str:
    return f"{ad}@{scope}"


# ------------------------------------------------------------------------------------------------
# Code-computed metric rows
# ------------------------------------------------------------------------------------------------

def code_metric(c: Candidate, req: Request) -> DecisionMetric:
    return DecisionMetric(
        ad_variant_id=c.ad_id, scope=ScopeRef(scope_id=c.scope_id),
        primary=PrimaryMetric(name=c.primary.name, value=c.primary.value, unit=c.primary.unit, status=c.primary.status),
        secondary=SecondaryMetric(name=req.secondary_metric, value=c.secondary.value_pct, unit="percent",
                                  status=c.secondary.status, operator=req.secondary_operator,
                                  limit=_clean(req.secondary_limit_pct), meets_limit=c.secondary.meets_limit),
        spend_usd=c.spend_usd, qualifying_outcomes=c.outcome.count)


def _close(a, b, tol=P6_TOLERANCE) -> bool:
    if a is None or b is None:
        return a is None and b is None
    return abs(float(a) - float(b)) <= tol + 1e-9


# ------------------------------------------------------------------------------------------------
# Citation membership (P7)
# ------------------------------------------------------------------------------------------------

def citation_ok(sid: str, ctx: CaseContext) -> bool:
    cf = ctx.case_file
    m = ID_RE.match(sid or "")
    if not m:
        media = {f.path for a in cf.ads for f in a.media}
        return sid in media
    kind = m.group(1)
    return {
        "case": lambda: sid == ctx.case_id,
        "campaign": lambda: sid == ctx.campaign_id,
        "scope": lambda: sid in ctx.scope_ids,
        "delivery": lambda: sid in ctx.all_delivery_ids,
        "ad": lambda: sid in ctx.ad_ids,
        "outcome-report": lambda: sid in ctx.report_ids,
        "secondary-report": lambda: sid in ctx.report_ids,
        "ad-limit": lambda: sid in ctx.limit_ids,
        "video-segment": lambda: sid in ctx.segment_ids,
        "ab-test": lambda: sid in ctx.comparison_ids,
    }.get(kind, lambda: False)()


# ------------------------------------------------------------------------------------------------
# Allocation rule R1 (D13; eval_plan S-7). E1: reproduces all 37 reference allocations.
# ------------------------------------------------------------------------------------------------

R1_TEXT = ("Rank the pairs that are proven, open and not hard-stopped by value per dollar of past spend "
           "(outcomes per dollar for cost_per_outcome and max_confirmed_outcomes, net value per dollar for "
           "net_value); fund each in that order with min(budget left, ad-limit in force, scope room left); skip an "
           "indivisible booking that cannot be funded in full; leave the rest unallocated. When indivisible blocks "
           "compete, keep the combination with the largest projected total (sum of amount x value per dollar).")
BLOCK_SEARCH_MAX_PAIRS = 8        # exhaustive search over funding orders (8! = 40,320); scored cases have at most 7


@dataclass
class AllocationResult:
    allocations: list[Allocation]
    unallocated_usd: float
    ranking: list[dict] = field(default_factory=list)       # funded and unfunded candidates in rank order
    not_ranked: list[dict] = field(default_factory=list)    # candidates excluded before ranking, with the reason
    selection: str = ""                                     # set when the block search overrode the plain order

    def amounts(self) -> dict[tuple, float]:
        return {(a.ad_variant_id, a.scope.scope_id): float(a.allocation_usd) for a in self.allocations}


def value_per_dollar(c: Candidate, objective: str) -> float:
    """Higher is better. cost_per_outcome: outcomes per dollar (= 1 / cost); net_value: net value / spend;
    max_confirmed_outcomes: outcomes / spend."""
    v = float(c.primary.value)
    spend = c.spend_usd
    if objective == "cost_per_outcome":
        return 1.0 / v if v > 0 else math.inf
    if spend <= 0:
        return math.inf if v > 0 else -math.inf
    return v / spend


def _fill(order: list[Candidate], ctx: CaseContext) -> tuple[dict[tuple, float], dict[tuple, dict]]:
    """R1's fill rule over one order: min(budget left, ad-limit, scope room left); an indivisible block is funded in
    full or skipped. Returns the funded amounts and, per pair, what happened and which cap set the amount."""
    cf, req = ctx.case_file, ctx.case_file.request
    budget = req.budget_usd
    scope_left = {s.scope_id: s.room_usd for s in cf.scopes}
    funded: dict[tuple, float] = {}
    notes: dict[tuple, dict] = {}
    for c in order:
        key = (c.ad_id, c.scope_id)
        caps = {"budget left": budget}
        source = {"budget left": ctx.case_id}             # the record a citation of each cap points to
        if c.ad_limit and c.ad_limit.max_spend_usd is not None:
            lab = f"{c.ad_limit.limit_id} (${_num(c.ad_limit.max_spend_usd)})"
            caps[lab], source[lab] = c.ad_limit.max_spend_usd, c.ad_limit.limit_id
        if scope_left.get(c.scope_id) is not None:
            sc = cf.scope(c.scope_id)
            lab = f"{c.scope_id} room left ({sc.room_source})"
            caps[lab] = scope_left[c.scope_id]
            source[lab] = c.scope_id if sc.room_source == "scope cap" else ctx.campaign_id   # D10: the brief
        amt = max(0.0, min(caps.values()))
        binding = min(caps, key=caps.get)
        if c.ad_limit and "indivisible" in c.ad_limit.flags and amt + MONEY_TOLERANCE < (c.ad_limit.max_spend_usd or 0):
            notes[key] = {"funded_usd": 0, "why": f"indivisible booking needs ${_num(c.ad_limit.max_spend_usd)}; "
                                                  f"only ${_num(_clean(amt))} left"}
            continue
        amt = round(amt, 2)
        if amt <= 0:
            notes[key] = {"funded_usd": 0, "why": f"no room: {binding} is $0"}
            continue
        funded[key] = amt
        notes[key] = {"funded_usd": _clean(amt), "why": f"limited by {binding}", "binding_source": source[binding]}
        budget -= amt
        if scope_left.get(c.scope_id) is not None:
            scope_left[c.scope_id] -= amt
    return funded, notes


def _projected_total(funded: dict[tuple, float], by_key: dict[tuple, Candidate], objective: str) -> float:
    return sum(a * value_per_dollar(by_key[k], objective) for k, a in funded.items())


def allocate(ctx: CaseContext) -> AllocationResult:
    cf, req = ctx.case_file, ctx.case_file.request
    hard = _hard_stop_pairs(ctx)
    ranked, not_ranked = [], []
    for c in cf.candidates:
        pair = _pair(c.ad_id, c.scope_id)
        if pair in hard:
            not_ranked.append({"pair": pair, "reason": f"hard stop in {', '.join(hard[pair])} (interpretation)"})
        elif c.blocks or not c.proven:
            not_ranked.append({"pair": pair, "reason": "; ".join(c.blocks) or "not proven"})
        else:
            ranked.append(c)
    ranked.sort(key=lambda c: (-value_per_dollar(c, req.objective), c.scope_id, c.ad_id))
    funded, notes = _fill(ranked, ctx)
    selection = ""
    has_block = any(c.ad_limit and "indivisible" in c.ad_limit.flags for c in ranked)
    if has_block and 1 < len(ranked) <= BLOCK_SEARCH_MAX_PAIRS:
        # E5 finding 2: greedy per-dollar order can book the cheaper block and leave no room for a block that
        # buys more. Replay the same fill over every order; keep the largest projected total (ties keep R1).
        by_key = {(c.ad_id, c.scope_id): c for c in ranked}
        plain = best_total = _projected_total(funded, by_key, req.objective)
        best = None
        for perm in itertools.permutations(ranked):
            f, n = _fill(list(perm), ctx)
            t = _projected_total(f, by_key, req.objective)
            if t > best_total + 1e-6:
                best_total, best = t, (f, n)
        if best is not None:
            funded, notes = best
            selection = (f"Indivisible blocks: the combination funded projects a total of {round(best_total, 2)} "
                         f"(sum of amount x value per dollar) against {round(plain, 2)} for the plain ranking order, "
                         "so it was kept.")
    ranking = []
    for i, c in enumerate(ranked, 1):
        key = (c.ad_id, c.scope_id)
        ranking.append({"rank": i, "pair": _pair(*key), "value_per_dollar": round(value_per_dollar(c, req.objective), 4),
                        "primary": c.primary.value, **notes[key]})
    allocations = [Allocation(ad_variant_id=c.ad_id, scope=ScopeRef(scope_id=c.scope_id),
                              allocation_usd=_clean(funded[(c.ad_id, c.scope_id)]))
                   for c in ranked if (c.ad_id, c.scope_id) in funded]
    unalloc = _clean(req.budget_usd - sum(float(a.allocation_usd) for a in allocations))
    return AllocationResult(allocations, unalloc, ranking, not_ranked, selection)


def merge_evidence(model_refs: list[EvidenceRef], code_refs: list[EvidenceRef]) -> list[EvidenceRef]:
    """E3 (eval_plan S-10): the model's citations first, then every code citation it did not already make.
    Deduplicated by source_id; where both cite an ID, the model's detail is kept."""
    out, seen = [], set()
    for e in list(model_refs) + list(code_refs):
        if e.source_id not in seen:
            seen.add(e.source_id)
            out.append(e)
    return out


def complete_plan(body: PlanBody | FinalPlan, ctx: CaseContext) -> FinalPlan:
    """The model's fields plus the code allocation (D13) and the code citations (S-10). Nested models are passed
    through, so exclude_unset dumps keep exactly what the model set."""
    a = allocate(ctx)
    return FinalPlan(allocations=a.allocations, unallocated_budget_usd=a.unallocated_usd,
                     decision_metrics=body.decision_metrics, creative_recommendations=body.creative_recommendations,
                     comparisons=body.comparisons, evidence_refs=merge_evidence(body.evidence_refs,
                                                                                code_evidence(ctx, a)),
                     rationale=body.rationale)


# ------------------------------------------------------------------------------------------------
# G3
# ------------------------------------------------------------------------------------------------

def _hard_stop_pairs(ctx: CaseContext) -> dict[str, list[str]]:
    """pair -> limit_ids that S2 flagged as hard stops (G2 already checked the quotes)."""
    out: dict[str, list[str]] = defaultdict(list)
    interp = ctx.interpretation
    if interp:
        for hs in interp.hard_stops:
            pair = ctx.case_file.limit_pairs.get(hs.limit_id)
            if pair:
                out[pair].append(hs.limit_id)
    return out


def check_plan(plan: FinalPlan, ctx: CaseContext, p6_tol: float = P6_TOLERANCE) -> list[Violation]:
    """p6_tol: absolute tolerance on decision-metric values (E2 measures the smallest that accepts 37/37)."""
    cf, req = ctx.case_file, ctx.case_file.request
    V: list[Violation] = []
    add = lambda *a: V.append(Violation(check=a[0], where=a[1], found=a[2], allowed=a[3]))  # noqa: E731
    budget = req.budget_usd
    hard = _hard_stop_pairs(ctx)
    cand_list = ", ".join(_pair(a, s) for a, s in sorted(ctx.candidate_pairs)) or "none"

    # P1-P4 on allocations
    per_pair: dict[tuple, float] = defaultdict(float)
    per_scope: dict[str, float] = defaultdict(float)
    total = 0.0
    for al in plan.allocations:
        ad, sc, amt = al.ad_variant_id, al.scope.scope_id, float(al.allocation_usd)
        where = _pair(ad, sc)
        total += amt
        if amt <= 0:
            add("P4", where, f"${_num(amt)}", "an amount > 0 (leave unfunded pairs out of allocations)")
        c = cf.candidate(ad, sc)
        if c is None:
            add("P1", where, "not a delivered pair in an eligible scope of this case", f"one of: {cand_list}")
            continue
        per_pair[(ad, sc)] += amt
        per_scope[sc] += amt
        scope = cf.scope(sc)
        if scope.status == "closed":
            add("P2", where, f"{sc} has a $0 scope cap (closed)", "no allocation in a closed scope")
        if c.ad_limit and (c.ad_limit.max_spend_usd == 0 or "hard_stop" in c.ad_limit.flags):
            add("P2", where, f"{c.ad_limit.limit_id} in force allows $0", "no allocation")
        for lid in hard.get(where, []):
            add("P2", where, f"hard stop in {lid} (from the interpretation)", "no allocation")
        if not c.proven:
            add("P3", where, "; ".join(c.blocks) or "not proven",
                "only pairs with a confirmed primary and a confirmed secondary that meets the limit")
    for (ad, sc), amt in per_pair.items():
        c = cf.candidate(ad, sc)
        where = _pair(ad, sc)
        if c.ad_limit and c.ad_limit.max_spend_usd is not None:
            lim = c.ad_limit.max_spend_usd
            if amt > lim + MONEY_TOLERANCE:
                add("P4", where, f"${_num(amt)}", f"max ${_num(lim)} ({c.ad_limit.limit_id})")
            if "indivisible" in c.ad_limit.flags and abs(amt - lim) > MONEY_TOLERANCE:
                add("P4", where, f"${_num(amt)}", f"exactly ${_num(lim)} or nothing (indivisible booking, "
                                                  f"{c.ad_limit.limit_id})")
    for sc, amt in per_scope.items():
        room = cf.scope(sc).room_usd
        if room is not None and amt > room + MONEY_TOLERANCE:
            add("P4", sc, f"${_num(amt)} allocated in this scope", f"max ${_num(room)} ({cf.scope(sc).room_source})")
    if total > budget + MONEY_TOLERANCE:
        add("P4", "budget", f"${_num(total)} allocated", f"max ${_num(budget)} (budget_usd)")

    # P5
    expected = budget - total
    if not _close(plan.unallocated_budget_usd, expected, MONEY_TOLERANCE):
        add("P5", "unallocated_budget_usd", _num(plan.unallocated_budget_usd),
            f"{_num(_clean(expected))} (budget {_num(budget)} minus rollout allocations; test costs are not subtracted)")

    # P6
    other_pairs = {(o.ad_id, o.scope_id) for o in cf.other_deliveries}
    listed = set()
    for m in plan.decision_metrics:
        ad, sc = m.ad_variant_id, m.scope.scope_id
        where = f"decision_metrics {_pair(ad, sc)}"
        listed.add((ad, sc))
        if m.primary.name != req.objective:
            add("P6", where + " primary.name", m.primary.name, req.objective)
        if m.secondary.name != req.secondary_metric:
            add("P6", where + " secondary.name", m.secondary.name, req.secondary_metric)
        if m.secondary.operator != req.secondary_operator:
            add("P6", where + " secondary.operator", m.secondary.operator, req.secondary_operator)
        if not _close(m.secondary.limit, req.secondary_limit_pct):
            add("P6", where + " secondary.limit", _num(m.secondary.limit), _num(req.secondary_limit_pct))
        c = cf.candidate(ad, sc)
        if c is None:
            if (ad, sc) not in other_pairs:
                add("P6", where, "not a delivered pair of this case", f"one of: {cand_list}")
            continue
        ref = code_metric(c, req)
        for part in ("primary", "secondary"):
            got, exp = getattr(m, part), getattr(ref, part)
            if got.status != exp.status:
                add("P6", f"{where} {part}.status", got.status, exp.status)
            if not _close(got.value, exp.value, p6_tol):
                add("P6", f"{where} {part}.value", _num(got.value), _num(exp.value))
            if got.unit != exp.unit:
                add("P6", f"{where} {part}.unit", got.unit, exp.unit)
        if m.secondary.meets_limit != ref.secondary.meets_limit:
            add("P6", f"{where} secondary.meets_limit", _num(m.secondary.meets_limit), _num(ref.secondary.meets_limit))
        if "spend_usd" in m.model_fields_set and m.spend_usd is not None and not _close(m.spend_usd, c.spend_usd):
            add("P6", f"{where} spend_usd", _num(m.spend_usd), _num(c.spend_usd))
        if "qualifying_outcomes" in m.model_fields_set and m.qualifying_outcomes != c.outcome.count:
            add("P6", f"{where} qualifying_outcomes", _num(m.qualifying_outcomes), _num(c.outcome.count))
        if m.secondary.numerator is not None and m.secondary.numerator != c.secondary.numerator:
            add("P6", f"{where} secondary.numerator", _num(m.secondary.numerator), _num(c.secondary.numerator))
        if m.secondary.denominator is not None and m.secondary.denominator != c.secondary.denominator:
            add("P6", f"{where} secondary.denominator", _num(m.secondary.denominator), _num(c.secondary.denominator))
    for (ad, sc) in per_pair:
        if (ad, sc) not in listed:
            add("P6", f"decision_metrics {_pair(ad, sc)}", "missing for a funded pair",
                "a decision_metrics row for every funded pair")

    # P7
    cited = set()
    for e in plan.evidence_refs:
        cited.add(e.source_id)
        if not citation_ok(e.source_id, ctx):
            add("P7", f"evidence_refs {e.source_id}", "not a record of this case visible at as_of",
                "IDs from the case file or tool results")
    for r in plan.creative_recommendations:
        if r.source_id is not None and not citation_ok(r.source_id, ctx):
            add("P7", f"creative_recommendations source_id {r.source_id}",
                "not a record of this case visible at as_of", "IDs from the case file or tool results, or null")
    for (ad, sc) in per_pair:
        c = cf.candidate(ad, sc)
        missing = [rid for rid in c.outcome.report_ids + c.secondary.report_ids if rid not in cited]
        if missing:
            add("P7", f"evidence_refs for funded {_pair(ad, sc)}", f"missing {', '.join(missing)}",
                "cite the outcome and secondary report of every funded pair")

    # P8
    comp_arms = {x.comparison_id: {a.arm_id for a in x.arms} for x in cf.comparisons}
    interp = ctx.interpretation
    # E5 finding 3: booking prices misread as test prices forced an invented test. Require one only when asked.
    prices_given = bool(interp and interp.test_prices and "test" in interp.asks)
    deadline_given = bool(interp and interp.test_result_needed_by)
    proposed = [c for c in plan.comparisons if c.status == "proposed"]
    for i, c in enumerate(plan.comparisons):
        where = f"comparisons[{i}]"
        if c.status == "analyzed":
            if c.comparison_id not in comp_arms:
                add("P8", where + " comparison_id", _num(c.comparison_id),
                    ", ".join(sorted(comp_arms)) or "none: this case has no completed comparison; use status proposed")
            else:
                bad = [a for a in c.arms if a not in comp_arms[c.comparison_id]]
                if bad or not c.arms:
                    add("P8", where + " arms", ", ".join(c.arms) or "[]",
                        f"arm IDs of {c.comparison_id}: {', '.join(sorted(comp_arms[c.comparison_id]))}")
            if not (c.finding or "").strip():
                add("P8", where + " finding", "empty", "what the completed test showed")
        else:
            if c.comparison_id is not None:
                add("P8", where + " comparison_id", c.comparison_id, "null for a proposed test")
            if not (c.decision_rule or "").strip():
                add("P8", where + " decision_rule", "empty", "the result that would change the plan")
            if prices_given:
                for f in ("estimated_cost_usd", "available_for_test_usd", "fits_budget"):
                    if getattr(c, f) is None:
                        add("P8", f"{where} {f}", "missing", "required: the request gives test prices")
            if deadline_given and c.fits_deadline is None:
                add("P8", where + " fits_deadline", "missing", "required: the request gives a date for the result")
        if c.available_for_test_usd is not None and not _close(c.available_for_test_usd, plan.unallocated_budget_usd,
                                                               MONEY_TOLERANCE):
            add("P8", where + " available_for_test_usd", _num(c.available_for_test_usd),
                f"{_num(plan.unallocated_budget_usd)} (= unallocated_budget_usd)")
        if c.estimated_cost_usd is not None and c.available_for_test_usd is not None and c.fits_budget is not None:
            ok = c.estimated_cost_usd <= c.available_for_test_usd + MONEY_TOLERANCE
            if c.fits_budget != ok:
                add("P8", where + " fits_budget", _num(c.fits_budget),
                    f"{_num(ok)} (estimated {_num(c.estimated_cost_usd)} vs available {_num(c.available_for_test_usd)})")
    if prices_given and not proposed:
        add("P8", "comparisons", "no proposed test", "a proposed test with cost fields: the request gives test prices")

    if not plan.rationale.strip():
        add("P8", "rationale", "empty", "a brief explanation of the plan")

    # P9 (D13): the allocation is the code allocation
    want = allocate(ctx).amounts()
    got: dict[tuple, float] = defaultdict(float)
    for al in plan.allocations:
        got[(al.ad_variant_id, al.scope.scope_id)] += float(al.allocation_usd)
    if set(got) != set(want) or any(abs(got[k] - want[k]) > MONEY_TOLERANCE for k in want):
        fmt = lambda d: ", ".join(f"{_pair(*k)} ${_num(_clean(v))}" for k, v in sorted(d.items())) or "nothing"  # noqa: E731
        add("P9", "allocations", fmt(dict(got)), f"the code allocation (rule R1): {fmt(want)}")
    return V


def gate(plan: FinalPlan, ctx: CaseContext) -> None:
    v = check_plan(plan, ctx)
    if v:
        raise PolicyViolation(v)


# ------------------------------------------------------------------------------------------------
# Repair (§7.3) and fallback (D8)
# ------------------------------------------------------------------------------------------------

def _estimated_test_cost(ctx: CaseContext) -> float | None:
    interp = ctx.interpretation
    if not interp or not interp.test_prices or "test" not in interp.asks:
        return None
    return sum(p.usd * (2 if p.per_arm else 1) for p in interp.test_prices)


def repair(plan: FinalPlan, ctx: CaseContext) -> tuple[FinalPlan, list[str]]:
    cf, req = ctx.case_file, ctx.case_file.request
    changes: list[str] = []

    # Allocations (P1-P5, P9): the code allocation is the source of truth (D13)
    code = allocate(ctx)
    allocations, unalloc = code.allocations, code.unallocated_usd
    got: dict[tuple, float] = defaultdict(float)
    for al in plan.allocations:
        got[(al.ad_variant_id, al.scope.scope_id)] += float(al.allocation_usd)
    if dict(got) != code.amounts():
        changes.append(f"allocations replaced with the code allocation (P9): {len(plan.allocations)} -> "
                       f"{len(allocations)} entries")
    if not _close(plan.unallocated_budget_usd, unalloc, MONEY_TOLERANCE):
        changes.append(f"unallocated_budget_usd {_num(plan.unallocated_budget_usd)} -> {_num(unalloc)} (P5)")
    funded = {(a.ad_variant_id, a.scope.scope_id) for a in allocations}

    # Decision metrics: code values for candidate pairs (P6)
    other_pairs = {(o.ad_id, o.scope_id) for o in cf.other_deliveries}
    metrics, seen = [], set()
    for m in plan.decision_metrics:
        key = (m.ad_variant_id, m.scope.scope_id)
        c = cf.candidate(*key)
        if c is not None:
            ref = code_metric(c, req)
            if ref.model_dump(exclude_unset=True) != m.model_dump(include=set(ref.model_fields_set), exclude_unset=True):
                changes.append(f"decision_metrics {_pair(*key)} replaced with code values (P6)")
            metrics.append(ref)
            seen.add(key)
        elif key in other_pairs and m.primary.name == req.objective and m.secondary.name == req.secondary_metric:
            metrics.append(m)
        else:
            changes.append(f"dropped decision_metrics {_pair(*key)} (P6)")
    for key in funded - seen:
        metrics.append(code_metric(cf.candidate(*key), req))
        changes.append(f"added decision_metrics for funded {_pair(*key)} (P6)")

    # Evidence (P7)
    refs = []
    for e in plan.evidence_refs:
        if citation_ok(e.source_id, ctx):
            refs.append(e)
        else:
            changes.append(f"dropped citation {e.source_id} (P7)")
    cited = {e.source_id for e in refs}
    for key in sorted(funded):
        c = cf.candidate(*key)
        for rid in c.outcome.report_ids:
            if rid not in cited:
                refs.append(EvidenceRef(source_id=rid, detail=f"{_pair(*key)}: {c.outcome.count} qualifying outcomes "
                                                              f"on ${_num(c.spend_usd)} spend"))
                changes.append(f"added citation {rid} for funded {_pair(*key)} (P7)")
        for rid in c.secondary.report_ids:
            if rid not in cited:
                refs.append(EvidenceRef(source_id=rid, detail=f"{_pair(*key)}: {req.secondary_metric} "
                                                              f"{_num(c.secondary.value_pct)}%"))
                changes.append(f"added citation {rid} for funded {_pair(*key)} (P7)")
    recs = []
    for r in plan.creative_recommendations:
        if r.source_id is not None and not citation_ok(r.source_id, ctx):
            changes.append(f"cleared creative source_id {r.source_id} (P7)")
            r = r.model_copy(update={"source_id": None})
        recs.append(r)

    # Comparisons (P8)
    comp_arms = {x.comparison_id: {a.arm_id for a in x.arms} for x in cf.comparisons}
    est_default = _estimated_test_cost(ctx)
    comps = []
    for c in plan.comparisons:
        upd: dict = {}
        if c.status == "analyzed":
            if c.comparison_id not in comp_arms or not c.arms or any(a not in comp_arms[c.comparison_id] for a in c.arms) \
                    or not (c.finding or "").strip():
                changes.append(f"dropped analyzed comparison {c.comparison_id} (P8)")
                continue
        else:
            if not (c.decision_rule or "").strip():
                changes.append("dropped proposed comparison without a decision_rule (P8)")
                continue
            if c.comparison_id is not None:
                upd["comparison_id"] = None
            if est_default is not None and c.estimated_cost_usd is None:
                upd["estimated_cost_usd"] = _clean(est_default)
        est = upd.get("estimated_cost_usd", c.estimated_cost_usd)
        if c.available_for_test_usd is not None or (c.status == "proposed" and est_default is not None):
            upd["available_for_test_usd"] = unalloc
        avail = upd.get("available_for_test_usd", c.available_for_test_usd)
        if est is not None and avail is not None:
            upd["fits_budget"] = bool(est <= avail + MONEY_TOLERANCE)
        changed = {k: v for k, v in upd.items() if getattr(c, k) != v or k not in c.model_fields_set}
        if changed:
            changes.append(f"comparison {c.comparison_id or 'proposed'}: set {changed} (P8)")
            c = c.model_copy(update=changed)
            for k in changed:            # make the new values count as set for exclude_unset dumps
                c.model_fields_set.add(k)
        comps.append(c)

    new = FinalPlan(allocations=allocations, unallocated_budget_usd=unalloc, decision_metrics=metrics,
                    creative_recommendations=recs, comparisons=comps, evidence_refs=refs,
                    rationale=plan.rationale.strip() or "Plan repaired by the policy gate.")
    return new, changes


def code_evidence(ctx: CaseContext, alloc: AllocationResult) -> list[EvidenceRef]:
    """Citations code can state on its own: the request, each candidate's reports, and the cap behind each amount."""
    cf, req = ctx.case_file, ctx.case_file.request
    refs = [EvidenceRef(source_id=ctx.case_id, detail=f"${_num(req.budget_usd)} budget; {req.secondary_metric} "
                                                      f"{req.secondary_operator} {_num(req.secondary_limit_pct)}%")]
    funded = alloc.amounts()
    for c in cf.candidates:
        pair = _pair(c.ad_id, c.scope_id)
        tag = "funded" if (c.ad_id, c.scope_id) in funded else "not funded"
        for rid in c.outcome.report_ids:
            refs.append(EvidenceRef(source_id=rid, detail=f"{pair} ({tag}): {_num(c.outcome.count)} qualifying "
                                                          f"outcomes, {c.outcome.status}, on ${_num(c.spend_usd)} spend"))
        for rid in c.secondary.report_ids:
            refs.append(EvidenceRef(source_id=rid, detail=f"{pair} ({tag}): {req.secondary_metric} "
                                                          f"{_num(c.secondary.value_pct)}%, {c.secondary.status}"))
    seen = {r.source_id for r in refs}
    for r in alloc.ranking:
        src = r.get("binding_source")
        if src and src not in seen:
            refs.append(EvidenceRef(source_id=src, detail=f"sets the {r['pair']} amount (${_num(r['funded_usd'])}): "
                                                          f"{r['why'].removeprefix('limited by ')}"))
            seen.add(src)
    return refs


def fallback_rationale(ctx: CaseContext, alloc: AllocationResult, reason: str, limit: int = 6) -> str:
    funded = [r for r in alloc.ranking if r["funded_usd"]]
    unfunded = [f"{r['pair']} ({r['why']})" for r in alloc.ranking if not r["funded_usd"]] + \
               [f"{r['pair']} ({r['reason']})" for r in alloc.not_ranked]
    parts = [f"Automated fallback: the planning model did not return a valid plan ({reason}); the allocation, metrics "
             f"and citations below come from code, and no creative recommendations or comparisons were written."]
    if funded:
        parts.append("Funded by rule R1 (value per dollar of past spend): " + "; ".join(
            f"{r['pair']} ${_num(r['funded_usd'])} ({r['why']})" for r in funded[:limit]) + ".")
    else:
        parts.append("No pair qualifies for funding (each needs a confirmed result and a passing secondary metric).")
    if unfunded:
        parts.append("Not funded: " + "; ".join(unfunded[:limit]) + ("; ..." if len(unfunded) > limit else "") + ".")
    if alloc.selection:
        parts.append(alloc.selection)
    parts.append(f"${_num(alloc.unallocated_usd)} of ${_num(ctx.budget_usd)} is left unallocated.")
    if ctx.interpretation is None:
        parts.append("The request interpretation was unavailable, so hard stops stated only in ad-limit reason "
                     "texts were not checked.")
    return " ".join(parts)


def fallback_row(ctx: CaseContext, reason: str) -> FinalPlan:
    """D8 as amended (2026-12-13): the code allocation, code-computed metrics and citations, no creative
    recommendations or comparisons, and the failure stated in the rationale. Outcome label stays 'fallback'."""
    cf, req = ctx.case_file, ctx.case_file.request
    alloc = allocate(ctx)
    return FinalPlan(
        allocations=alloc.allocations, unallocated_budget_usd=alloc.unallocated_usd,
        decision_metrics=[code_metric(c, req) for c in cf.candidates], creative_recommendations=[],
        comparisons=[], evidence_refs=code_evidence(ctx, alloc), rationale=fallback_rationale(ctx, alloc, reason))
