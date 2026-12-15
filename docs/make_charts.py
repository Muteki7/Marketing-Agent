"""Render the README charts from saved results. Offline: no model calls, no API key.

  python docs/make_charts.py        # writes docs/img/<name>-light.svg and <name>-dark.svg

Needs matplotlib (not a dependency of the solution itself). Every number is parsed from the saved reports:
  evaluation/evaluation.md            verdict and judge counts of the full run
  evaluation/usage_report.md          tokens, prices and cost of the full run
  code/eval/results/*/metrics.json    experiment metrics
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "img"
RESULTS = ROOT / "code" / "eval" / "results"

THEMES = {
    "light": {"surface": "#ffffff", "ink": "#191919", "ink2": "#666666", "grid": "#e7e7e7", "axis": "#c2c2c2",
              "series": ["#257de0", "#f47230", "#00b894"]},
    "dark": {"surface": "#191919", "ink": "#efefef", "ink2": "#9c9c9c", "grid": "#303030", "axis": "#474747",
             "series": ["#338ced", "#e76624", "#00a888"]},
}
GOOD, WARNING, CRITICAL = "#0aac23", "#fbb315", "#dc3c3d"
INSIDE = {WARNING: "#0b0b0b"}                # label ink inside a fill; white on every other colour


# ---------------------------------------------------------------------------------------------- parsing
def find(pattern: str, text: str, what: str) -> re.Match:
    m = re.search(pattern, text, re.M)
    if not m:
        raise SystemExit(f"cannot parse {what}: the report format changed")
    return m


def read_verdicts() -> tuple[dict[str, int], dict[str, int]]:
    t = (ROOT / "evaluation" / "evaluation.md").read_text(encoding="utf-8")
    gate = {k: int(find(rf"^\| {k} \| (\d+) \|$", t, k)[1])
            for k in ("pass", "pass_with_repair", "fallback_code_only", "fail")}
    line = find(r"^Judge verdicts: (.+)\.$", t, "judge verdicts")[1]
    judge = {k: int(n) for k, n in (p.rsplit(" ", 1) for p in line.split(", "))}
    return gate, judge


def read_usage() -> dict:
    t = (ROOT / "evaluation" / "usage_report.md").read_text(encoding="utf-8")
    gen = t.split("## Evaluation judge")[0]
    row = find(r"^\| claude-haiku-5-5 \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \| ([\d,]+) \| "
               r"([\d.]+) \|$", gen, "generation usage row")
    _, inp, out, cache_w, cache_r, total = (int(x.replace(",", "")) for x in row.groups()[:6])
    price = find(r"claude-haiku-5-5: in ([\d.]+), out ([\d.]+), cache read ([\d.]+), cache write ([\d.]+?)\.?$",
                 t, "prices")
    p_in, p_out, p_read, p_write = (float(x) for x in price.groups())
    if cache_w:
        raise SystemExit("cache writes are no longer zero: add them to the chart")
    tokens = {"Uncached input": inp, "Cached input": cache_r, "Output": out}
    cost = {"Uncached input": inp * p_in / 1e6, "Cached input": cache_r * p_read / 1e6, "Output": out * p_out / 1e6}
    reported = float(row[7])
    if sum(tokens.values()) != total or abs(sum(cost.values()) - reported) > 1e-4:
        raise SystemExit("token or cost parts do not add up to the reported totals")
    return {"tokens": tokens, "cost": cost, "total_tokens": total, "total_cost": reported,
            "per_request": find(r"Estimated total cost: .*per request: \$([\d.]+)", gen, "cost per request")[1]}


def read_experiment(exp: str) -> dict:
    """{metric: {mean, min, max}} for an experiment ID with exactly one results folder."""
    dirs = sorted(RESULTS.glob(f"{exp}_*"))
    if len(dirs) != 1:
        raise SystemExit(f"{exp}: expected one results folder, found {len(dirs)}")
    return json.loads((dirs[0] / "metrics.json").read_text(encoding="utf-8"))["across_repeats"]["metrics"]


# ---------------------------------------------------------------------------------------------- drawing
def canvas(w: float, h: float, th: dict):
    """A figure whose axes use pixel units (96 per inch), y pointing down."""
    fig = plt.figure(figsize=(w / 96, h / 96), facecolor=th["surface"])
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(h, 0)
    ax.axis("off")
    return fig, ax


def text(ax, x, y, s, color, size=12, weight="normal", ha="left", va="center"):
    return ax.text(x, y, s, color=color, fontsize=size * 0.75, fontweight=weight, ha=ha, va=va,
                   parse_math=False)                      # "$" is a dollar sign here


def segmented_bar(ax, x, y, w, parts, th, fmt, h=28):
    """One whole split into parts [(name, value, color)]; a legend below names them in block order. A value that
    does not fit inside its block is printed beside its name in the legend instead."""
    total = sum(v for _, v, _ in parts)
    shown = [p for p in parts if p[1] > 0]
    tiny = [p for p in shown if w * p[1] / total < 3]          # drawn 3 px wide so they stay visible
    usable = w - 2 * (len(shown) - 1) - 3 * len(tiny)
    scale = usable / (total - sum(v for _, v, _ in tiny))
    cx, inside = x, set()
    for name, v, color in shown:
        bw = 3 if (name, v, color) in tiny else scale * v
        if bw > 12:
            ax.add_patch(FancyBboxPatch((cx, y), bw, h, boxstyle="round,pad=0,rounding_size=4", lw=0, fc=color))
        else:
            ax.add_patch(Rectangle((cx, y), bw, h, lw=0, fc=color))
        if bw > 48:
            text(ax, cx + 10, y + h / 2, fmt(v), INSIDE.get(color, "#ffffff"), 12, "bold")
            inside.add(name)
        cx += bw + 2
    lx = x
    for name, v, color in parts:
        ax.add_patch(FancyBboxPatch((lx, y + h + 12), 10, 10, boxstyle="round,pad=0,rounding_size=2", lw=0, fc=color))
        label = name if name in inside else f"{name}: {fmt(v)}"
        t = text(ax, lx + 16, y + h + 17.5, label, th["ink2"], 12)
        lx += 16 + t.get_window_extent().width * 96 / ax.figure.dpi + 20


def chart_verdicts(th):
    gate, judge = read_verdicts()
    n, nj = sum(gate.values()), sum(judge.values())
    fig, ax = canvas(820, 262, th)
    text(ax, 24, 26, "Two different measures of the full run", th["ink"], 16, "bold")
    text(ax, 24, 62, f"Our own gate, re-run on all {n} rows", th["ink"], 13, "bold")
    text(ax, 796, 62, "Internal consistency, not accuracy", th["ink2"], 12, ha="right")
    segmented_bar(ax, 24, 76, 772, [("Pass", gate["pass"], GOOD),
                                    ("Pass with repair", gate["pass_with_repair"], th["ink2"]),
                                    ("Code-only fallback", gate["fallback_code_only"], WARNING),
                                    ("Fail", gate["fail"], CRITICAL)], th, str)
    text(ax, 24, 162, f"LLM judge on the written text, {nj} cases", th["ink"], 13, "bold")
    text(ax, 796, 162, "Same model family grading itself", th["ink2"], 12, ha="right")
    segmented_bar(ax, 24, 176, 772, [("Pass", judge["pass"], GOOD), ("Weak", judge["weak"], WARNING),
                                     ("Fail", judge["fail"], CRITICAL)], th, str)
    return fig


def chart_experiments(th):
    rows = [("E3", "E3, first model run"), ("E4", "E4, baseline (3 repeats)"), ("E7", "E7, media descriptions on"),
            ("E10", "E10, API")]
    data = {e: read_experiment(e) for e, _ in rows}
    ypos = {"E3": 124, "E4": 154, "E7": 184, "E10": 252}
    panels = [("evidence_recall", "Evidence recall", 0, 1), ("comparison_agree", "Comparisons agree", 0, 1),
              ("judge_evidence", "Judge: evidence", 1, 5), ("judge_reasoning", "Judge: reasoning", 1, 5),
              ("judge_decision", "Judge: decision", 1, 5)]
    fig, ax = canvas(900, 350, th)
    text(ax, 24, 26, "Experiment results, grouped by case set", th["ink"], 16, "bold")
    text(ax, 24, 48, "Compare within a group only: the two groups use different cases and backends.", th["ink2"], 12)
    text(ax, 24, 96, "dev10 (10 tuning cases, CLI)", th["ink"], 12, "bold")
    text(ax, 24, 224, "holdout12 (12 held-out cases, API)", th["ink"], 12, "bold")
    for e, label in rows:
        text(ax, 24, ypos[e], label, th["ink2"], 12)
    x0, pw, gap = 212, 104, 34
    for i, (key, title, lo, hi) in enumerate(panels):
        left = x0 + i * (pw + gap)
        px = lambda v: left + pw * (v - lo) / (hi - lo)     # noqa: E731
        text(ax, left, 74, title, th["ink"], 12, "bold")
        for tick in ((0, 0.5, 1) if hi == 1 else (1, 3, 5)):
            for y0, y1 in ((108, 200), (238, 270)):
                ax.plot([px(tick)] * 2, [y0, y1], color=th["grid"], lw=0.75, zorder=1)
            text(ax, px(tick), 284, f"{tick:g}", th["ink2"], 11, ha="center")
        for e, _ in rows:
            m, y = data[e].get(key), ypos[e]
            if m is None:
                text(ax, left + pw / 2, y, "not judged", th["ink2"], 11, ha="center")
                continue
            c = th["series"][0]
            if m["max"] > m["min"]:
                ax.plot([px(m["min"]), px(m["max"])], [y, y], color=c, lw=4.5, alpha=0.35, zorder=2,
                        solid_capstyle="round")
            ax.plot([px(m["mean"])], [y], "o", ms=7.5, mfc=th["surface"] if e == "E3" else c,
                    mec=c if e == "E3" else th["surface"], mew=1.5, zorder=3)
            text(ax, px(m["mean"]) - 12 if m["min"] == m["max"] else px(m["min"]) - 9, y, f"{m['mean']:.2f}",
                 th["ink"], 11, ha="right")
    text(ax, 24, 312, "Dot: mean. Band: range over the 3 repeats of E4.", th["ink2"], 12)
    text(ax, 24, 330, "Hollow dot: E3 ran before code citations were merged into every plan, so its recall is a "
         "before/after point.", th["ink2"], 12)
    return fig


def chart_cost(th):
    u = read_usage()
    fig, ax = canvas(820, 262, th)
    text(ax, 24, 26, "Output is a small share of the tokens and most of the cost", th["ink"], 16, "bold")

    def parts(d):
        return [(k, v, th["series"][i]) for i, (k, v) in enumerate(d.items())]

    def share(total):
        return lambda v: f"{100 * v / total:.0f}%"

    text(ax, 24, 62, f"Tokens: {u['total_tokens'] / 1e6:.1f}M for 500 requests", th["ink"], 13, "bold")
    segmented_bar(ax, 24, 76, 772, parts(u["tokens"]), th, share(u["total_tokens"]))
    text(ax, 24, 162, f"Estimated cost: ${u['total_cost']:.2f}, or ${u['per_request']} per request", th["ink"], 13,
         "bold")
    text(ax, 796, 162, "Generation only; token counts x list prices", th["ink2"], 12, ha="right")
    segmented_bar(ax, 24, 176, 772, parts(u["cost"]), th, share(u["total_cost"]))
    return fig


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({"font.family": ["Segoe UI", "DejaVu Sans"], "svg.fonttype": "path",
                         "svg.hashsalt": "readme-charts"})
    for name, draw in (("verdicts", chart_verdicts), ("experiments", chart_experiments), ("cost", chart_cost)):
        for mode, th in THEMES.items():
            fig = draw(th)
            path = OUT / f"{name}-{mode}.svg"
            fig.savefig(path, facecolor=th["surface"], metadata={"Date": None})
            plt.close(fig)
            print(path.relative_to(ROOT).as_posix())


if __name__ == "__main__":
    main()
