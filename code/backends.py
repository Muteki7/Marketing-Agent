"""LLM backends behind one interface (build_approach §11, D12).

loop.py only ever sees Turn and Msg objects, never anthropic types or CLI output.

  ApiBackend  anthropic.Anthropic(); used for the API smoke test, the final run, and every reported cost.
  CliBackend  one fresh `claude -p` process per turn on the user's own subscription, for local iteration
              and evals only (personal, local use; §11.8). Ported from the user's claude_p.py guide (§11).

Setup checks for the CLI (§10 step 4):  python backends.py setup-check [--model ID]
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path
from typing import Any, Literal, Protocol

from pydantic import BaseModel, Field, ValidationError


class ToolCall(BaseModel):
    id: str
    name: str
    args: dict[str, Any]


class Usage(BaseModel):
    input_tokens: int = 0
    output_tokens: int = 0
    cache_creation_input_tokens: int = 0
    cache_read_input_tokens: int = 0
    cost_usd_estimate: float | None = None      # CLI only: list-price estimate, never a charge (§11.6)


class Turn(BaseModel):
    text: str = ""
    tool_calls: list[ToolCall] = Field(default_factory=list)
    stop: Literal["tool_use", "end_turn", "max_tokens", "refusal", "error", "other"]
    error: str | None = None                     # protocol/parse problem (stop=error) or the unknown stop reason
    usage: Usage | None = None
    model: str | None = None
    request_id: str | None = None
    latency_ms: int | None = None
    raw: list[dict] | None = None                # API assistant content, replayed unchanged (thinking blocks)


class ToolResult(BaseModel):
    tool_use_id: str
    name: str
    content: str
    is_error: bool = False


class Msg(BaseModel):
    """Neutral message: user text and tool results, or assistant text and tool calls."""
    role: Literal["user", "assistant"]
    text: str = ""
    tool_calls: list[ToolCall] = Field(default_factory=list)
    tool_results: list[ToolResult] = Field(default_factory=list)
    raw: list[dict] | None = None


class LLMBackend(Protocol):
    name: Literal["api", "cli"]
    model: str

    def complete(self, *, system: str, messages: list[Msg], tools: list[dict], force_tool: bool) -> Turn: ...


class BackendError(RuntimeError):
    """The call failed after retries; the case falls back (§4). The model never sees it."""


class UsageLimitError(BackendError):
    """A subscription usage limit: stop the whole batch, never retry (§11.5)."""


class RefusalError(BackendError):
    """The model declined (stop_reason refusal). run.py re-runs the case on the escalation model (Sonnet 5.5)."""


ROOT = Path(__file__).resolve().parents[1]


def load_env_file(path: Path | None = None) -> None:
    """Read KEY=VALUE lines from the repository-root .env into os.environ (never overrides a set variable,
    never prints values). The CLI backend still scrubs every ANTHROPIC* variable from its child processes."""
    p = path or ROOT / ".env"
    if not p.is_file():
        return
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k, v = k.strip().removeprefix("export ").strip(), v.strip().strip('"').strip("'")
        if k and k not in os.environ:
            os.environ[k] = v


# ------------------------------------------------------------------------------------------------
# API
# ------------------------------------------------------------------------------------------------

# Models that reject forced tool_choice ("any"/"tool") with a 400 (claude-api skill, 2026-11).
# On these the loop relies on tool_choice auto, the prompt, and its nudges (§4) instead of forcing.
NO_FORCED_TOOL_CHOICE = ("claude-haiku-5-5", "claude-sonnet-5-5")
# Models for which the claude-api skill recommends server-side refusal fallbacks by default.
SERVER_FALLBACK_MODELS = ("claude-haiku-5-5", "claude-sonnet-5-5")
FALLBACK_BETA = "server-side-fallback-2026-07-01"


def _refusal_detail(resp) -> str:
    d = getattr(resp, "stop_details", None)
    return f" (category {getattr(d, 'category', None)})" if d is not None else ""


class ApiBackend:
    name: Literal["api"] = "api"

    def __init__(self, model: str, max_tokens: int = 16000, effort: str | None = None,
                 server_fallbacks: bool = True, client=None):
        import anthropic                          # imported here so the CLI backend needs no SDK
        self._anthropic = anthropic
        if client is None:
            load_env_file()
        # credentials from the environment or .env, never logged; max_retries absorbs 429/529 at higher concurrency
        self.client = client or anthropic.Anthropic(max_retries=6)
        self.model = model
        self.max_tokens = max_tokens
        self.effort = effort
        self.server_fallbacks = server_fallbacks and model.startswith(SERVER_FALLBACK_MODELS)

    @staticmethod
    def to_api_messages(messages: list[Msg]) -> list[dict]:
        out = []
        for m in messages:
            if m.role == "user":
                content: list[dict] = [{"type": "tool_result", "tool_use_id": r.tool_use_id, "content": r.content,
                                        "is_error": r.is_error} for r in m.tool_results]
                if m.text:
                    content.append({"type": "text", "text": m.text})
            elif m.raw is not None:
                content = m.raw
            else:
                content = ([{"type": "text", "text": m.text}] if m.text else []) + \
                          [{"type": "tool_use", "id": c.id, "name": c.name, "input": c.args} for c in m.tool_calls]
            out.append({"role": m.role, "content": content})
        return out

    def complete(self, *, system: str, messages: list[Msg], tools: list[dict], force_tool: bool) -> Turn:
        tool_params = [dict(t) for t in tools]
        if tool_params:
            tool_params[-1]["cache_control"] = {"type": "ephemeral"}       # tools + system cached as one prefix
        forced = force_tool and not self.model.startswith(NO_FORCED_TOOL_CHOICE)
        kwargs: dict[str, Any] = dict(
            model=self.model, max_tokens=self.max_tokens,
            system=[{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
            messages=self.to_api_messages(messages), tools=tool_params,
            tool_choice={"type": "any"} if forced else {"type": "auto"})
        if self.effort:
            kwargs["output_config"] = {"effort": self.effort}
        t0 = time.monotonic()
        try:
            if self.server_fallbacks:
                resp = self.client.beta.messages.create(betas=[FALLBACK_BETA], fallbacks="default", **kwargs)
            else:
                resp = self.client.messages.create(**kwargs)
        except self._anthropic.APIError as e:      # after the SDK's own retries (429/529/5xx)
            raise BackendError(f"{type(e).__name__}: {getattr(e, 'status_code', '')}") from e
        latency = int((time.monotonic() - t0) * 1000)
        text = "".join(b.text for b in resp.content if b.type == "text")
        calls = [ToolCall(id=b.id, name=b.name, args=dict(b.input)) for b in resp.content if b.type == "tool_use"]
        stop_map = {"tool_use": "tool_use", "end_turn": "end_turn", "max_tokens": "max_tokens", "refusal": "refusal"}
        stop = stop_map.get(resp.stop_reason, "other")
        if stop == "tool_use" and not calls:
            stop = "end_turn"
        u = resp.usage
        return Turn(text=text, tool_calls=calls, stop=stop,
                    error=(None if stop not in ("other", "refusal") else
                           f"stop_reason={resp.stop_reason}" + _refusal_detail(resp)),
                    usage=Usage(input_tokens=u.input_tokens or 0, output_tokens=u.output_tokens or 0,
                                cache_creation_input_tokens=u.cache_creation_input_tokens or 0,
                                cache_read_input_tokens=u.cache_read_input_tokens or 0),
                    model=resp.model, request_id=getattr(resp, "_request_id", None), latency_ms=latency,
                    raw=[b.model_dump(mode="json", exclude_none=True) for b in resp.content])


# ------------------------------------------------------------------------------------------------
# CLI (claude -p): "the model describes, your code decides", history replayed as text (§11.3)
# ------------------------------------------------------------------------------------------------

ALLOWED_AUTH = {"claude.ai", "oauth_token"}
KEEP_ENV = {"CLAUDE_CONFIG_DIR"}
LIMIT_RE = re.compile(r"You['’]ve hit your [\w\s\-]*limit", re.I)
VERSION_RE = re.compile(r"(\d+\.\d+\.\d+)\s*\(Claude Code\)")


class CliError(BackendError):
    pass


class CliCall(BaseModel):
    name: str
    args: dict[str, Any] = Field(default_factory=dict)


class CliReply(BaseModel):
    tool_calls: list[CliCall] = Field(min_length=1)


def key_free_env(base: dict | None = None) -> dict:
    """Drop every ^(ANTHROPIC|CLAUDE) variable except CLAUDE_CONFIG_DIR, then add our own (§11.4)."""
    src = dict(os.environ if base is None else base)
    env = {k: v for k, v in src.items() if not re.match(r"(?i)^(ANTHROPIC|CLAUDE)", k) or k.upper() in KEEP_ENV}
    env.update({"CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1",
                "DISABLE_AUTOUPDATER": "1"})
    return env


def _version(path: str) -> str | None:
    try:
        r = subprocess.run([path, "--version"], capture_output=True, text=True, timeout=30)
        m = VERSION_RE.search(r.stdout.strip())
        return m.group(1) if r.returncode == 0 and m else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def find_claude(explicit: str | None = None) -> str:
    """CLAUDE_BIN, then PATH, then ~/.local/bin, then the newest VS Code extension; claude.exe only on Windows."""
    exe = "claude.exe" if os.name == "nt" else "claude"
    home = Path.home()
    explicit = explicit or os.environ.get("CLAUDE_BIN")
    cands = [explicit] if explicit else []
    cands += [str(Path(d) / exe) for d in os.environ.get("PATH", "").split(os.pathsep) if d]
    cands += [str(home / ".local" / "bin" / exe)]
    ext_root = home / ".vscode" / "extensions"
    if ext_root.is_dir():
        def ver(p: Path):
            m = re.match(r"anthropic\.claude-code-(\d+)\.(\d+)\.(\d+)", p.name)
            return tuple(map(int, m.groups())) if m else (-1,)
        for d in sorted(ext_root.iterdir(), key=ver, reverse=True):
            if ver(d) != (-1,):
                cands.append(str(d / "resources" / "native-binary" / exe))
    for c in cands:
        if c and Path(c).is_file() and (os.name != "nt" or c.lower().endswith(".exe")) and _version(c):
            return c
    raise CliError("Claude Code binary not found. Set CLAUDE_BIN to claude(.exe).")


_AUTH_CACHE: dict[str, tuple[float, dict]] = {}
_AUTH_LOCK = threading.Lock()


def check_auth(claude: str, env: dict, max_age_s: int = 600) -> dict:
    with _AUTH_LOCK:
        hit = _AUTH_CACHE.get(claude)
        if hit and time.time() - hit[0] < max_age_s:
            return hit[1]
        with tempfile.TemporaryDirectory(prefix="claude-auth-") as tmp:
            r = subprocess.run([claude, "auth", "status"], env=env, cwd=tmp, capture_output=True, text=True,
                               timeout=30)
        try:
            status = json.loads(r.stdout)                      # read stdout even on a non-zero exit
        except json.JSONDecodeError:
            raise CliError(f"`claude auth status` gave no JSON: {r.stdout[:200]!r}")
        if not status.get("loggedIn"):
            raise CliError("Claude Code is not signed in. Run `claude` and /login with your subscription.")
        if status.get("authMethod") not in ALLOWED_AUTH:
            raise CliError(f"Refusing: authMethod={status.get('authMethod')!r} could bill the API.")
        safe = {k: status.get(k) for k in ("loggedIn", "authMethod", "subscriptionType")}   # no email kept
        _AUTH_CACHE[claude] = (time.time(), safe)
        return safe


PROTOCOL = """
# Reply protocol

You have no native tools in this session. To call tools, reply with ONLY one JSON object, no prose and no code
fences, in exactly this shape:

{"tool_calls": [{"name": "<tool name>", "args": {<arguments matching the tool's input_schema>}}]}

Include at least one call. You may include several independent calls. The results come back in the next message.
"""


def render_catalogue(tools: list[dict]) -> str:
    parts = ["# Tools"]
    for t in tools:
        parts.append(f"## {t['name']}\n{t['description']}\ninput_schema:\n"
                     f"{json.dumps(t['input_schema'], separators=(',', ':'))}")
    return "\n\n".join(parts)


def render_history(messages: list[Msg]) -> str:
    out = ["# Conversation so far (read-only)"]
    for m in messages:
        if m.role == "user":
            if m.tool_results:
                out.append("## Tool results")
                for r in m.tool_results:
                    out.append(f"[{'error' if r.is_error else 'ok'}] {r.name} ({r.tool_use_id}):\n{r.content}")
            if m.text:
                out.append(f"## User\n{m.text}")
        else:
            calls = [{"name": c.name, "args": c.args} for c in m.tool_calls]
            out.append("## Assistant\n" + (json.dumps({"tool_calls": calls}, separators=(",", ":")) if calls
                                           else (m.text or "")))
    out.append("---\nThe history above is read-only. Reply with one new JSON object.")
    return "\n\n".join(out)


def unwrap_structured_output(reply: CliReply) -> tuple[CliReply, bool]:
    """E3 (case_12): the CLI model sometimes wraps its whole reply as one call to a tool named StructuredOutput,
    with the real {"tool_calls": [...]} inside its args. Treat that inner list as the reply."""
    if len(reply.tool_calls) == 1 and reply.tool_calls[0].name == "StructuredOutput":
        inner = reply.tool_calls[0].args.get("tool_calls")
        if isinstance(inner, list) and inner:
            try:
                return CliReply.model_validate({"tool_calls": inner}), True
            except ValidationError:
                pass
    return reply, False


def parse_cli_reply(text: str) -> CliReply:
    s = text.strip()
    s = re.sub(r"^```(?:json)?\s*|\s*```$", "", s)
    start = s.find("{")
    if start < 0:
        raise ValueError("no JSON object in the reply")
    obj, _ = json.JSONDecoder().raw_decode(s[start:])
    return CliReply.model_validate(obj)


class CliBackend:
    name: Literal["cli"] = "cli"

    def __init__(self, model: str, timeout: int = 300, use_json_schema: bool = False, claude_bin: str | None = None):
        self.model = model
        self.timeout = timeout
        self.use_json_schema = use_json_schema
        self.claude = find_claude(claude_bin)
        self.env = key_free_env()
        self._turns = 0
        self._lock = threading.Lock()

    def run_raw(self, system: str, prompt: str, schema: dict | None = None, env: dict | None = None) -> dict:
        """One isolated call: empty temp cwd, no tools/settings/MCP/hooks, prompt on stdin."""
        env = env if env is not None else self.env
        check_auth(self.claude, env)
        tmp = tempfile.mkdtemp(prefix="claude-p-")
        try:
            sys_file = Path(tmp, "system.md")
            sys_file.write_text(system, encoding="utf-8")
            cwd = Path(tmp, "cwd")
            cwd.mkdir()
            args = [self.claude, "-p", "--model", self.model, "--tools", "", "--system-prompt-file", str(sys_file),
                    "--output-format", "json", "--no-session-persistence", "--setting-sources", "",
                    "--strict-mcp-config", "--disable-slash-commands", "--settings", '{"disableAllHooks":true}']
            if schema is not None:
                args += ["--json-schema", json.dumps(schema, separators=(",", ":"))]
            try:
                r = subprocess.run(args, input=prompt, env=env, cwd=cwd, capture_output=True, text=True,
                                   encoding="utf-8", timeout=self.timeout)
            except subprocess.TimeoutExpired:                 # subprocess.run kills the child on timeout
                raise CliError(f"claude -p timed out after {self.timeout}s")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)
        try:
            out = json.loads(r.stdout)                         # read stdout even on a non-zero exit
        except json.JSONDecodeError:
            msg = (r.stdout or "") + (r.stderr or "")
            if LIMIT_RE.search(msg):
                raise UsageLimitError(LIMIT_RE.search(msg).group(0))
            raise CliError(f"exit {r.returncode}, no JSON on stdout. stderr tail: {(r.stderr or '')[-300:]}")
        text = str(out.get("result") or out.get("errors") or "")
        if LIMIT_RE.search(text):
            raise UsageLimitError(LIMIT_RE.search(text).group(0))
        if out.get("is_error") or out.get("subtype") != "success":
            raise CliError(f"{out.get('subtype')}: {text[:300]}")
        return out

    def complete(self, *, system: str, messages: list[Msg], tools: list[dict], force_tool: bool) -> Turn:
        full_system = system + "\n\n" + render_catalogue(tools) + "\n" + PROTOCOL
        prompt = render_history(messages)
        schema = CliReply.model_json_schema() if self.use_json_schema else None
        t0 = time.monotonic()
        out = self.run_raw(full_system, prompt, schema)
        latency = int((time.monotonic() - t0) * 1000)
        with self._lock:
            self._turns += 1
            n = self._turns
        u = out.get("usage") or {}
        usage = Usage(input_tokens=u.get("input_tokens", 0) or 0, output_tokens=u.get("output_tokens", 0) or 0,
                      cache_creation_input_tokens=u.get("cache_creation_input_tokens", 0) or 0,
                      cache_read_input_tokens=u.get("cache_read_input_tokens", 0) or 0,
                      cost_usd_estimate=out.get("total_cost_usd"))
        text = out.get("result") or ""
        try:
            reply = CliReply.model_validate(out["structured_output"]) if out.get("structured_output") \
                else parse_cli_reply(text)
        except (ValueError, ValidationError) as e:
            return Turn(text=text[:2000], stop="error", usage=usage, model=self.model, latency_ms=latency,
                        error=f"reply did not match the protocol: {str(e)[:300]}")
        reply, unwrapped = unwrap_structured_output(reply)
        calls = [ToolCall(id=f"cli-{n}-{i}", name=c.name, args=c.args) for i, c in enumerate(reply.tool_calls)]
        return Turn(tool_calls=calls, stop="tool_use", usage=usage, model=self.model, latency_ms=latency,
                    text="[cli: unwrapped a StructuredOutput wrapper]" if unwrapped else "")


# ------------------------------------------------------------------------------------------------
# CLI setup checks (§10 step 4, §11.4): binary, auth, fake-key test, trivial call, --json-schema
# ------------------------------------------------------------------------------------------------

def setup_check(model: str) -> dict:
    report: dict[str, Any] = {}
    claude = find_claude()
    report["binary"] = {"path": claude, "version": _version(claude)}
    env = key_free_env()
    report["auth"] = check_auth(claude, env, max_age_s=0)
    be = CliBackend(model=model, timeout=180, claude_bin=claude)

    out = be.run_raw("Reply with exactly the word: pong", "ping")
    report["trivial_call"] = {"result": str(out.get("result"))[:40], "keys": sorted(out)[:25],
                              "has_usage": "usage" in out}

    poisoned = key_free_env({**os.environ, "ANTHROPIC_API_KEY": "sk-invalid-test",
                             "ANTHROPIC_AUTH_TOKEN": "sk-invalid-test"})
    try:
        out = be.run_raw("Reply with exactly the word: pong", "ping", env=poisoned)
        report["fake_key_test"] = {"passed": True, "result": str(out.get("result"))[:40]}
    except CliError as e:
        report["fake_key_test"] = {"passed": False, "error": str(e)[:200]}

    try:
        out = be.run_raw("Call the tool that answers.", 'Reply with {"tool_calls":[{"name":"answer","args":{}}]}',
                         schema=CliReply.model_json_schema())
        so = out.get("structured_output")
        report["json_schema"] = {"works": so is not None and bool(CliReply.model_validate(so).tool_calls),
                                 "structured_output": so}
    except (CliError, ValidationError) as e:
        report["json_schema"] = {"works": False, "error": str(e)[:200]}

    turn = be.complete(system="You are a test harness.", messages=[Msg(role="user", text="Call the echo tool with "
                       "text 'hi'.")], tools=[{"name": "echo", "description": "Echo text back.",
                                               "input_schema": {"type": "object", "properties": {
                                                   "text": {"type": "string"}}, "required": ["text"]}}],
                       force_tool=True)
    report["protocol_turn"] = {"stop": turn.stop, "calls": [c.model_dump() for c in turn.tool_calls],
                               "error": turn.error}
    return report


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["setup-check"])
    ap.add_argument("--model", default="claude-haiku-5-5")
    a = ap.parse_args()
    print(json.dumps(setup_check(a.model), indent=1, default=str))
    sys.exit(0)
