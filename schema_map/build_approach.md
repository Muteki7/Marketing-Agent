# Build approach: hand-off

**For:** the agent session that builds the solution in `code/`.
**Goal:** carry out the decisions below without reopening them.
**Read first:**
- `schema_map/Schema.md`: the data model, joins and business rules. This file assumes it and does not repeat it.
- `dataset/output_json.md`: the output fields.
- `SUBMISSION.md`: what `code.zip` must contain.
- `schema_map/eval_plan.md`: the check tiers T0/T1/T2 (§2), the eval harness to build in `code/eval/` (§8), and the experiments the separate experimenter session runs (§6).

**Status:** every design decision is settled (§1). The open items in §9 are for the build to measure, not to choose.

---

## 1. Decisions (settled with the user, 2026-12-12 and 2026-12-13)

| # | Decision |
| --- | --- |
| D1 | **Architecture:** a prompt chain with deterministic gates, not a free-roaming agent. Code builds the evidence; the LLM interprets and proposes; code checks. |
| D2 | **Retrieval:** exact, parameterized SQL keyed by IDs. No text-to-SQL. No BM25 or embeddings for evidence. Ranked retrieval is optional and only for choosing few-shot sample examples (§9). |
| D3 | **The model never supplies `case_id` or `as_of`.** They're bound in a per-case `CaseContext` that every handler receives. |
| D4 | **IDs are checked against the case with Pydantic validation context** (`model_validate(raw, context={"case": ctx})` plus a `field_validator` reading `info.context`). Each tool keeps one static JSON schema. `Literal` is only for fixed vocabularies. |
| D5 | **Seam 6:** the model proposes the plan; the policy code checks it. A rejected plan gets one retry with reasons. After that, code repairs it deterministically (§7.3) or falls back (D8). |
| D6 | **Module split:** `schema.py`, `db.py`, `tools.py`, `policy.py`, `loop.py`, `run.py`, plus `prompts/` (§2). |
| D7 | **Ad-limit version in force:** **strict.** Use the latest version with `effective_on <= as_of` **and** `reported_on <= as_of`. |
| D8 | **When a case fails** (turn limit, or retries and repair don't produce a valid plan), write a **safe fallback row**. *Amended 2026-12-13 (after D13): the row carries the code allocation and code-computed metrics and citations, has no creative recommendations or comparisons, and states the failure in its rationale. It keeps the outcome label `fallback`, and `evaluation.md` gives it the verdict `fallback_code_only` (the allocation is valid, the written analysis is missing).* The original version allocated nothing and left the full budget unallocated. |
| D9 | **Ineligible deliveries never count**, including when pooling an A/B arm. *(From the earlier session.)* |
| D10 | **An eligible scope with no cap and no ad-limit is bookable.** Its cap is the campaign brief's budget; in practice the request's `budget_usd` is lower and binds. *(From the earlier session.)* |
| D11 | **Client:** the plain `anthropic.Anthropic()` SDK, with a hand-written loop and hand-written tools. No agent framework. |
| D12 | **Two LLM backends behind one interface**, chosen by `--backend api\|cli` (default `api`): <br>• `cli` runs `claude -p` on the user's subscription, for free iteration and evals. <br>• `api` is used for the wiring smoke test, the final run, and every reported token and cost figure. <br>The backends live in a new `backends.py`, an addition to D6. See §11. |
| D13 | **Allocation is computed by code** (2026-12-13, after E1 reproduced all 37 reference allocations; **amends D5 for allocations only**). `policy.allocate()` (rule R1, ranked by value per dollar of past spend) fills `allocations` and `unallocated_budget_usd`. The model writes the other fields, and G3 adds check P9 (the allocation equals the code allocation). Details and the planned exception-constraints variant: `eval_plan.md` §0 (S-7, §0.7). *Amended after E5 (S-16):* when indivisible blocks compete, the combination with the largest projected total is kept. |

---

## 2. File layout

```
code/
  schema.py     Pydantic models: CaseContext, CaseFile, tool args and results, Interpretation, FinalPlan and its output-column models
  db.py         read-only connections (file:...?mode=ro), ATTACH, parameterized queries, build_case_file(case_id) -> CaseFile
  tools.py      tool handlers, REGISTRY, tool_defs()
  policy.py     gate checks, PolicyViolation, repair(), fallback_row()
  backends.py   Turn/ToolCall/Usage, LLMBackend, ApiBackend, CliBackend, CLI safety checks (§11)
  loop.py       run_tool_loop(), dispatch() and its error handling (the "except ladder"), Recorder
  run.py        batch over the request CSV -> output.csv at repo root; writes the usage report; settings (models, limits, prices, VERSION_RULE="strict")
  prompts/      interpret.md, plan.md   (system prompts as files; the submission must include prompts)
  runs/<run_id>/  generated: traces/<case_id>.jsonl, usage.jsonl, policy.jsonl
  eval/         the eval harness: run_eval, case sets, T1 scorer, judge, verdicts, offline experiments, results/ (see schema_map/eval_plan.md §8)
evaluation/     generated for code.zip: evaluation.md, usage_report.md
```

**Dependency direction:** `run → loop → tools → db`, `loop → backends`, and `run/loop → policy → schema`. `loop.py` only ever sees `Turn` objects, never `anthropic` types or CLI output. `schema.py` imports nothing from the project.

---

## 3. The chain, per case

```
S1 [code]  build_case_file(case_id)                      -> CaseFile          (db.py)
S2 [LLM]   interpret: question + brief + reason texts    -> Interpretation    (forced tool record_interpretation)
G2 [code]  gate: IDs belong to the case; numbers appear in the source text
S3 [LLM]   plan loop: case file + interpretation, drill-down tools, ends with submit_plan(FinalPlan)
G3 [code]  policy gate inside submit_plan: accept, or reject with reasons (1 retry) -> repair -> fallback
S4 [code]  serialize FinalPlan -> one output.csv row (compact single-line JSON, UTF-8, LF)
```

### S1: the case file
The case file is code-built and goes straight into the S3 prompt. It contains:
- the request row and the brief
- the eligible and ineligible scopes, each with a reason hint
- the candidate (ad, scope) pairs, each with:
  - its delivery
  - past spend
  - the latest visible outcome and secondary snapshots, with report IDs and status (`confirmed` / `pending` / `unavailable`)
  - cost per outcome or net value per dollar, computed by code
  - the secondary verdict
  - the ad-limit in force (strict, D7)
  - the scope room
  - `reason` text and its flags
- A/B comparisons touching the case's eligible deliveries, pooled per D9, with an `arm_unbalanced_after_eligibility_filter` flag
- video-segment availability and media metadata

Every row keeps its primary key. Rules are in `Schema.md` §5.

### S2: interpret
One call, `tool_choice` forced to `record_interpretation`. The output `Interpretation` holds:
- what's being asked: fund / test / creative edit / new creative
- per-ad values stated in the question text: `[{ad_id, usd, quote}]`
- test prices and fees, if given
- the date the test result is needed, if given
- hard stops read from `reason` texts: `[{limit_id, quote}]`
- free notes

**G2** rejects:
- IDs that aren't in the case
- a `quote` that isn't a substring of the source text
- numbers that don't appear in their quote

On rejection, S2 is re-asked once with the reasons.

### S3: plan
- **System prompt** (`prompts/plan.md`): the role, the key rules from `Schema.md` §5 in short form, and "use only IDs from the case file or tool results; finish by calling `submit_plan`".
- **User message:** the case file plus the interpretation.
- **Tools:** the drill-downs in §5 plus `submit_plan`.

### S4: serialize
- `FinalPlan.model_dump()` → `json.dumps(..., separators=(",", ":"))` per `_json` column.
- Pending values are `null`; measured zeros are `0`.
- Write output.csv with the csv module, `lineterminator="\n"`.

---

## 4. Seam 1: what ends the loop

| Event | Action |
| --- | --- |
| `submit_plan` accepted by G3 | **Done.** Return the plan. |
| `submit_plan` rejected, retry left | Return `is_error` with the violations and continue. |
| `submit_plan` rejected, no retry left | Leave the loop, then `repair()` (§7.3), then fallback if still invalid. |
| `stop_reason == "tool_use"` | Run every `tool_use` block. Send all results in **one** user message, each with its `tool_use_id`. Continue. |
| `stop_reason == "end_turn"` with no accepted plan | Send one nudge ("Call submit_plan with your plan"). A second occurrence means fallback. |
| `stop_reason == "max_tokens"` | Count it as a turn. Nudge once to submit a shorter plan, then fallback. |
| Any other `stop_reason` | Fallback, and record the reason. |
| Turns reach `MAX_TURNS` (start with 8) | Fallback. |
| SDK/API error after the client's built-in retries | The case fails, so fallback. The model never sees API errors. |

Recommended: set `tool_choice={"type": "any"}` in S3 so every turn is a tool call and the plan can only arrive through `submit_plan`. Check this against the current SDK docs; it may not combine with extended thinking.

---

## 5. Seam 4: how tools are declared

### 5.1 The registry
One registry drives both the tool definitions and dispatch.

```python
@dataclass(frozen=True)
class Tool:
    name: str
    description: str                 # says when to use it and what comes back
    args: type[BaseModel]
    handler: Callable[[BaseModel, CaseContext], BaseModel]   # receives already-validated args

REGISTRY: dict[str, Tool] = {t.name: t for t in [...]}

def tool_defs() -> list[dict]:
    return [{"name": t.name, "description": t.description,
             "input_schema": t.args.model_json_schema()} for t in REGISTRY.values()]
```

- Validation happens **once, in `dispatch()`**, not inside each handler. Handlers receive typed args and return a typed result model.
- Keep argument models flat: scalars and lists of IDs. Nested models produce `$defs`/`$ref`, which adds risk.

### 5.2 The S3 tool set
The case file already holds the bulk, so the tools are drill-downs only.

| Tool | Args (validated against the case) | Returns |
| --- | --- | --- |
| `get_outcome_history` | `delivery_id` | every visible snapshot with `measurement_definition` |
| `get_ad_limit_detail` | `ad_id`, `scope_id` | the versions visible at `as_of`, the one in force, the full `reason` |
| `get_ab_test` | `comparison_id` | arms, deliveries (eligible only), pooled counts, changed and held-fixed text |
| `get_video_segments` | `delivery_id` | segments with CTA clicks per 100 playbacks, plus video length |
| `get_media_info` | `ad_id` | per path: file name, type, size, dimensions, duration |
| `submit_plan` | `FinalPlan` | `{"accepted": true}`, or `is_error` with violations |

### 5.3 The validation-context pattern (D4)

```python
from pydantic import BaseModel, ValidationInfo, field_validator

class DeliveryArgs(BaseModel):
    delivery_id: str

    @field_validator("delivery_id")
    @classmethod
    def belongs_to_case(cls, v: str, info: ValidationInfo) -> str:
        ctx = (info.context or {}).get("case")
        if ctx is None:
            raise ValueError("internal: no case context")          # programming error; shows up in the trace
        if v not in ctx.delivery_ids:
            raise ValueError(f"{v} is not a delivery of this case. Valid: {', '.join(sorted(ctx.delivery_ids))}")
        return v

args = DeliveryArgs.model_validate(block.input, context={"case": ctx})
```

- `model_json_schema()` is unaffected by the context, so the tool schema stays static.
- `CaseContext` holds `case_id`, `as_of`, `decision_deadline`, `budget_usd`, and the sets of the case's scope, delivery, ad, limit, report, comparison and segment IDs. The eligible subset is held separately.

---

## 6. Seam 2: what an exception becomes (the except ladder)

The model sees every failure as a `tool_result` with `is_error: true` and a **short, actionable** message. It never sees raw exceptions or tracebacks; those go to the trace only.

```python
def dispatch(block, ctx, rec) -> dict:
    tool = REGISTRY.get(block.name)
    try:
        if tool is None:
            raise ToolError(f"Unknown tool '{block.name}'. Available: {', '.join(REGISTRY)}")
        args = tool.args.model_validate(block.input, context={"case": ctx})
        content, is_error = tool.handler(args, ctx).model_dump_json(), False
    except ValidationError as e:          # 1. wrong shape or an ID outside the case
        content, is_error = brief_validation(e), True      # "field: message" lines, max ~5
    except PolicyViolation as e:          # 2. submit_plan rejected by G3
        content, is_error = e.for_model(), True            # each violation with the expected value
    except ToolError as e:                # 3. domain problem, e.g. no segments for a non-video delivery
        content, is_error = str(e), True                   # says what to call or do instead
    except Exception as e:                # 4. sqlite3.Error or a bug: never the model's fault
        rec.exception(block, e)                            # full traceback to the trace only
        content, is_error = (f"Internal error in {block.name}; not caused by your input. "
                             "Continue with the evidence you have or use another tool."), True
    rec.tool_call(block, content, is_error)
    return {"type": "tool_result", "tool_use_id": block.id, "content": content, "is_error": is_error}
```

**Rules for the messages:**
- Name the field and say what's valid.
- Include the expected value when code knows it, e.g. "max for ad_12@scope_110 is 55 (ad-limit_10)".
- Never include file paths, SQL or stack traces.
- Count repeated identical errors. If the same call fails twice the same way, end that turn's nudge with "do not retry this call".

---

## 7. Seams 3 and 6: typed final answer and policy gate

### 7.1 `FinalPlan` (schema.py)
Mirror `dataset/output_json.md` exactly:
- `allocations: list[Allocation]` with `ad_variant_id`, `scope.scope_id`, `allocation_usd`
- `unallocated_budget_usd`
- `decision_metrics: list[DecisionMetric]`:
  - `primary` and `secondary` each with `name`, `value`, `unit`, `status`
  - `status: Literal["confirmed", "pending", "unavailable", "partial_window", "projected"]`
  - `operator: Literal["<=", ">="]`
  - `meets_limit: bool | None`
- `creative_recommendations: list[...]` with `ad_variant_id: str | None`, `element`, `proposed_change`, `reference`
- `comparisons: list[...]`:
  - `status: Literal["analyzed", "proposed"]`
  - `comparison_id: str | None`
  - `arms`, `varied`, `held_fixed: list[str]`
  - `finding` / `decision_rule`
  - optional `estimated_cost_usd`, `available_for_test_usd`, `fits_budget`, `fits_deadline`
  - `extra="allow"` for the sample sizes and timing the request may call for
- `evidence_refs: list[{source_id, detail}]`
- `rationale: str`

**Two layers of enforcement:**
- **Shape:** `FinalPlan` is the `submit_plan` input schema, so Pydantic checks it.
- **Meaning:** G3 checks the content.

### 7.2 Policy checks in G3
Each check below is derived from the data or the samples; the evidence is noted.

| Check | Rule | Evidence |
| --- | --- | --- |
| P1 Candidate | Every allocation's (ad, scope) is a delivered pair in this case's **eligible** scopes. | 59/59 sample allocations |
| P2 Open | Scope cap ≠ 0; the ad-limit in force (D7) > 0; no hard stop flagged in code or in S2 | Schema §5.4 |
| P3 Proven | A funded pair has a `confirmed` primary **and** a `confirmed` secondary with `meets_limit = true`, all computed by code. Pending or failed means unfunded. | samples: 59/59 funded pairs, 0 exceptions |
| P4 Room | Each amount > 0; ≤ the ad-limit in force; Σ per scope ≤ scope room (D10 for uncapped scopes); Σ ≤ `budget_usd` | Schema §5.4; 59/59 |
| P5 Arithmetic | `unallocated_budget_usd` = budget − Σ rollout allocations. Test costs are not subtracted. | problem_statement |
| P6 Metrics | Each `decision_metrics` value and status matches the code-computed value for that pair (tolerance to be set on the samples, §9) | samples 266/266 reproduced |
| P7 Citations | Each `source_id` exists, belongs to the case, and is visible at `as_of`. Each funded pair cites its outcome and secondary report. Kinds seen in samples: secondary-report, outcome-report, delivery, scope, case, ad, ad-limit, video-segment, ab-test. | script 18 |
| P8 Comparisons | `analyzed` → a real `comparison_id` and arm IDs touching the case, pooled per D9. `proposed` → `comparison_id = null` plus a `decision_rule`. If the request gives test prices: `estimated_cost_usd`, `available_for_test_usd` = unallocated, and a consistent `fits_budget`. | output_json.md |

`PolicyViolation.for_model()` lists each failed check on one line with the pair, the value found and the value allowed.

### 7.3 After rejection
1. **Rejected once:** return the violations; the model resubmits.
2. **Rejected twice:** `repair()` runs deterministically:
   - drop allocations failing P1–P3
   - clip amounts to their room (P4)
   - recompute P5
   - replace P6 metric values with the code values
   - drop citations failing P7
   - record every change in `policy.jsonl`

   If the repaired plan passes, it's used, marked `repaired` in the trace and the evaluation.
3. **Still invalid:** `fallback_row()` (D8).

**Case outcome labels:** `accepted` | `accepted_after_retry` | `repaired` | `fallback`.

---

## 8. Seam 5: what gets recorded

**`Recorder`** (in loop.py) writes JSON lines under `code/runs/<run_id>/`. The API key is never logged.

| File | One line per | Fields |
| --- | --- | --- |
| `usage.jsonl` | model call | run_id, **backend**, case_id, step (S2/S3), turn, model, input_tokens, output_tokens, cache_creation_input_tokens, cache_read_input_tokens, stop_reason, latency_ms, request_id |
| `traces/<case_id>.jsonl` | event | the messages sent and received (the case file as a hash plus its size after the first send), tool calls with args, results, is_error, duration, exceptions with tracebacks, nudges |
| `policy.jsonl` | gate decision | case_id, attempt, violations, repairs, outcome label |

**What `run.py` produces at the end:**
- **`evaluation/usage_report.md`**, built from `usage.jsonl` of the final full run, and **only from `backend=api` lines** (§11.6). It lists:
  - provider and model names
  - number of model calls
  - input and output tokens, including cache tokens
  - totals and averages per request (divided by the number of requests in the run)
  - estimated total cost and cost per request, per model and overall
- Prices come from a settings table in `run.py`, filled from Anthropic's current pricing at build time.
- The traces for the scored run go into `code.zip`, per SUBMISSION.md.

**Token efficiency:**
- Keep the system prompts and tool definitions byte-identical across cases, and mark them for prompt caching.
- The case file goes in the user message.

---

## 9. Open items: measure during the build, don't decide

| Item | How to settle it |
| --- | --- |
| How much to fund among passing pairs | The samples fund 59 of the 110 passing pairs listed in their `decision_metrics`; 10 cases spend the full budget, 25 spend part, 2 spend nothing (case_13, case_34). Derive the pattern (e.g. rank by cost per outcome, fill to room) from the 37 samples and state it in `prompts/plan.md`. P1–P8 still enforce the limits whatever the pattern is. |
| P6 tolerance and rounding | Compute the metrics for the 37 sample plans and match them to the sample values. |
| Model IDs for S2 and S3 | Choose from the current Claude models; record them in `run.py` settings and the usage report. |
| Media content | Whether the S3 model gets image or video frames (multimodal), or only metadata. **Ask the user before building it.** |
| Does `CliBackend` ship in `code.zip`? | It's a personal, local dev tool (§11.8). **Ask the user** whether to include it (default off, documented as dev-only) or leave it out of the staged submission. |
| Few-shot examples | Optional: choose the 1–2 nearest sample plans by `objective` + `success_event` (with BM25 and RRF on question text only if needed). Add last. |

---

## 10. Build order and acceptance checks

**Steps 1–4 are T0, the builder's exit gate.** The tiers are defined once, in `eval_plan.md` §2.
- All T0 checks run without model calls, except the CLI setup checks and the CLI smoke cases in step 4 (marked ⚡).
- Those ⚡ calls count against the CLI batch cap in `eval_plan.md` E-D4.
- Nothing in `eval_plan.md` §6 runs until T0 is fully green.

1. **T0 · `db.py` + `build_case_file`:**
   - On the 37 samples, reproduce spend and outcomes 266/266 and the cited report versions 269/269 and 270/270.
   - Port `schema_map/scripts/08_validate_samples.py`.
2. **T0 · `schema.py` output models:** all 37 rows of `sample_output.csv` parse into `FinalPlan`.
3. **T0 · `policy.py`:** G3 accepts all 37 sample plans with **zero** violations. Any violation means a wrong check or a wrong case file.
   - Unit tests for paths the samples never exercise:
     - D7 on case_50 (`ad_01` @ `scope_287` → `ad-limit_10`, $47)
     - D9 on `ab-test_219`
     - D10 on an uncapped scope (e.g. `scope_329` / case_38)
4. **T0 · `tools.py` + `loop.py` + `backends.py`:**
   - Unit tests for each rung of the except ladder (bad shape, ID from another case, domain error, injected exception).
   - Unit tests for `loop.py` using a **scripted fake backend** that returns pre-written `Turn`s. These cover every row of §4 (nudges, max turns, rejected and then accepted plans) with no model calls.
   - ⚡ `CliBackend` setup checks (§11.4):
     - binary found
     - `auth status` allowed
     - fake-key test passes
     - one trivial call parses
     - whether `--json-schema` works on this CLI version
   - ⚡ Then S2 and S3 with `--backend cli` on 3–5 sample cases, as a smoke test that a full case runs end to end. This isn't an experiment: don't tune prompts on it.
5. **`code/eval/`, the harness** (`eval_plan.md` §8): case sets, T1 scorer, T2 judge, deterministic verdicts, the offline E1/E2 tools, and `run_eval.py` with its safeguards (batch cap, stopping on usage limits, `--confirm-api`).
   - **Self-test, no model calls:** scoring the 37 reference plans against themselves must give `pair_f1` = 1, all errors 0 and `metric_agree` = 1.
   - **The builder doesn't run the experiments.**
6. **`run.py`, then hand over to the experimenter.**
   - **Who does what:** the experimenter runs `eval_plan.md` §6 (E1–E12) and writes results to `code/eval/results/`. The builder applies the recommended changes.
   - **In short, the sequence is:**
     1. **`cli` on the fixed 10 labelled samples** (E3 pilot, then the E4 baseline), scored against `sample_output.csv`.
     2. **💳 `api` smoke test** on 3 of those same labelled samples (E9). It checks the API wiring, and whether `api` scores roughly match `cli` scores.
     3. **💳 `api` on held-out** (E10, the deciding check). Optional: about 20 scored cases to project the full run's cost (E11).
     4. **💳 Full `api` run** on the 500 scored requests (E12) → `output.csv`. Check the header, the 500 case IDs, compact JSON and LF. Then the evaluation and usage reports.
   - 💳 = API credits: these steps need the user's go-ahead.

---

## 11. LLM backends: `api` and `cli` (D12)

**Source:** the user's guide `D:\Users\NK\Mini-Labs\October\Learnings\learnharness\Extra\Claude-p.md`.
- Read it before building `CliBackend`. Its §11 has a Python `claude_p.py` to port.
- Its facts are labelled *Measured* (Claude Code 2.1.3xx on Windows), *Docs* or *Unverified*.
- The parts this build depends on are summarised here, so this file stands on its own.

**What each backend is for:**
- `cli`: free iteration on the user's Claude subscription, for prompt work and evals.
- `api`: the wiring smoke test, the final run, and every token and cost figure that gets reported.

### 11.1 The interface (`backends.py`)

```python
class ToolCall(BaseModel):  id: str; name: str; args: dict
class Usage(BaseModel):     input_tokens: int; output_tokens: int
                            cache_creation_input_tokens: int = 0; cache_read_input_tokens: int = 0
class Turn(BaseModel):
    text: str = ""
    tool_calls: list[ToolCall] = []
    stop: Literal["tool_use", "end_turn", "max_tokens", "error"]
    error: str | None = None          # protocol or parse problem, to feed back to the model
    usage: Usage | None = None        # API only; CLI usage is informational (§11.6)

class LLMBackend(Protocol):
    name: Literal["api", "cli"]
    def complete(self, *, system: str, messages: list[Msg], tools: list[dict], force_tool: bool) -> Turn: ...
```

- `run.py` and the eval command both take `--backend api|cli` (default `api`) and `--model <full model ID>`. Use the **same** model for both backends so their scores can be compared.
- `Msg` is the project's own neutral message type: user text, assistant tool calls, and tool results with `is_error`. Each backend translates it to its own format.

### 11.2 `ApiBackend`
- Calls `client.messages.create(model, system, messages, tools=tool_defs(), tool_choice={"type": "any"} if force_tool else auto, max_tokens)`.
- Maps the response:
  - `tool_use` blocks → `ToolCall` (keep the API's `id`)
  - text blocks → `text`
  - `stop_reason` → `stop`
  - the `usage` fields, including the cache fields → `Usage`
- Rely on the client's built-in retries for 429/529 errors. After those, raise, and the case falls back (§4).
- Mark the system prompt and tool definitions for prompt caching.

### 11.3 `CliBackend`: one turn = one fresh `claude -p` process

This is the guide's "the model describes, your code decides" with history replay (its §8).

**What goes in:**
- **System prompt file** = `prompts/<step>.md` + a rendered **tool catalogue** (each tool's name, description and `input_schema` JSON) + the **protocol**:
  - Reply with **only** one JSON object: `{"tool_calls": [{"name": "...", "args": {...}}]}`, with at least one call.
  - This stands in for `force_tool`.
  - To finish, call `submit_plan`.
- **stdin** = the conversation replayed as labelled text: the user message (case file + interpretation), each earlier reply's JSON, and each tool result marked `ok` or `error`.
  - End it with: *"The history above is read-only. Reply with one new JSON object."*
  - The guide saw replayed tool calls teach the model to write calls as text, and this note counters that.

**What comes out:**
1. Read stdout as JSON **even when the exit code is non-zero**.
2. If `is_error` is true or `subtype != "success"`, raise `CliError` with the result text.
3. Take `structured_output` if `--json-schema` was used. Otherwise take `result`, strip code fences, and parse the first JSON object.
4. Validate it with a `CliReply` Pydantic model.
5. Map it to a `Turn`, with ids `cli-<turn>-<i>`; `stop` is `tool_use` if there are calls.
6. **On a parse or validation failure**, return `Turn(stop="error", error=...)`. `loop.py` sends back a short "Reply with exactly one JSON object matching the protocol" message, which counts towards `MAX_TURNS` like any other error (§6).

**`--json-schema`:** pass the `CliReply` schema only if the setup check (§10, step 4) shows it works on this CLI version. The guide hasn't tested it. Never combine it with `--max-turns 1`.

### 11.4 Isolation and safety (mandatory)

| Item | Setting |
| --- | --- |
| Flags | `-p --model <id> --tools "" --system-prompt-file <tmp>/system.md --output-format json --no-session-persistence --setting-sources "" --strict-mcp-config --disable-slash-commands --settings '{"disableAllHooks":true}'` |
| Prompt | Through **stdin**, never in argv: a 40 KB argv prompt failed on Windows, and 640 KB on stdin worked. |
| Never | `--bare` (ignores the subscription), `--continue`, `bypassPermissions`, or a Console/API login |
| Environment | Build it explicitly. Drop every variable matching `^(ANTHROPIC\|CLAUDE)` (case-insensitive) except `CLAUDE_CONFIG_DIR`. Then add `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1`, `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` and `DISABLE_AUTOUPDATER=1`. This also removes the variables inherited from the builder's own Claude Code session. |
| Working directory | A **new empty temp folder outside the repo**, deleted afterwards. With `--tools ""`, the model has **no file access**: it can't read `dataset/` or `sample_output.csv`, so it can't see the answers. Everything it knows is in the prompt. |
| Auth check | Before each batch, cached about 10 minutes, with the same environment: `claude auth status` must report `loggedIn` with `authMethod` `claude.ai` or `oauth_token`. Otherwise refuse to run. |
| Fake-key test | A `--selftest` command, run once per setup: launch with `ANTHROPIC_API_KEY=sk-invalid-test`; a real call must **succeed**. An "invalid API key" error means the scrub leaks. |
| Finding the binary | `CLAUDE_BIN` setting, then PATH, then `~/.local/bin`, then the newest VS Code extension's `resources/native-binary/`. On Windows only accept `claude.exe`, never a `.cmd` shim. Accept a candidate only if `--version` prints `x.y.z (Claude Code)`. |

### 11.5 Running batches
- **Speed:** about 2–6 s to start each process, plus model time. A case is one S2 call plus several S3 turns, so expect minutes per case.
- **Concurrency:** cap at **3–4** processes.
  - On Windows, each extra process in a burst starts about 1.3 s later.
  - Each process uses about 250 MB.
- **Timeouts:** set one per call (start at 300 s), and kill the process on timeout.
- **Usage limits:** any "You've hit your … limit" message **stops the batch**; never retry it.
- **Shared allowance:** these calls draw on the same 5-hour and weekly allowance as every interactive session, **including the builder's own session**.
- **The user keeps usage credits ("extra usage") off** in claude.ai settings. Never use 1M-context models.

### 11.6 Recording
- Every `usage.jsonl` and trace line carries `backend`.
- The CLI's `usage` and `total_cost_usd` are list-price estimates, not charges. Store them as `backend=cli`, **for information only**.
- `usage_report.md` is built **only** from an `api` run, the one that produced `output.csv`.

### 11.7 What `cli` doesn't test
It doesn't exercise:
- the API's tool-call plumbing (`tool_use` and `tool_result` blocks, IDs, parallel calls)
- `tool_choice`
- `stop_reason` handling
- real token costs and prompt caching
- Claude Code's own small effect on behaviour

This is why step 5.2 in §10 (the `api` smoke test on labelled samples) is required before the full run.

### 11.8 Terms of use
- **Allowed:** the user's own unmodified `claude` binary, signed in to the user's own subscription, run locally for the user's own development and evals.
- **Never:** reading, copying or storing credentials; using `cli` for a product or service other people use; heavy background volume.
- **Open (§9):** whether `CliBackend` ships in `code.zip`. Either way, `api` is the default.
