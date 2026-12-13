"""Stage the solution and build code.zip (SUBMISSION.md).

  python code/stage_submission.py --run <scored_run_id>            # stage + zip -> ./code.zip
  python code/stage_submission.py --run <scored_run_id> --no-zip   # stage only (inspect submission-stage/)

What goes in (paths as the README's commands expect them, solution files at the zip root):
  README.md, requirements.txt, .env.example                 from code/README.md, code/requirements.txt, .env.example
  code/                                                      the solution, prompts, evaluator, tests, media cache,
                                                             experiment results; only the scored run under code/runs/
  evaluation/evaluation.md, evaluation/usage_report.md       the reports of the scored run
  schema_map/Schema.md, build_approach.md, eval_plan.md      the design documents the README points to
What stays out: the dataset, other runs, caches, .env and keys, empty starter stubs, generated submissions.
A secret scan runs over every staged text file, and the finished zip is extracted to a temporary folder and checked.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
import tempfile
import time
import zipfile
from pathlib import Path

CODE = Path(__file__).resolve().parent
ROOT = CODE.parent

SKIP_DIRS = {"__pycache__", ".pytest_cache", ".mypy_cache", "runs", ".venv", "venv", "node_modules"}
SKIP_FILES = {".env"}
SKIP_SUFFIXES = {".pyc", ".pyo", ".zip"}
DESIGN_DOCS = ["Schema.md", "build_approach.md", "eval_plan.md"]
SECRET_RE = re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}")           # real Anthropic keys are long; docs use placeholders
TEXT_SUFFIXES = {".py", ".md", ".txt", ".json", ".jsonl", ".csv", ".example", ".yml", ".yaml", ".toml", ".cfg", ""}
REQUIRED = ["README.md", "requirements.txt", "code/run.py", "code/prompts/plan.md", "evaluation/evaluation.md",
            "evaluation/usage_report.md"]


def _copy_tree(src: Path, dst: Path) -> None:
    for p in sorted(src.rglob("*")):
        rel = p.relative_to(src)
        if any(part in SKIP_DIRS for part in rel.parts[:-1]) or (p.is_dir() and p.name in SKIP_DIRS):
            continue
        if p.is_dir():
            continue
        if p.name in SKIP_FILES or p.suffix in SKIP_SUFFIXES:
            continue
        if p.stat().st_size == 0 and p.suffix in (".py", ".md"):      # empty organiser stubs (code/main.py, ...)
            continue
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, out)


def _live_key() -> str | None:
    """The key this machine uses (environment or .env), only to check it was not staged. Never printed."""
    import os
    from backends import load_env_file
    load_env_file()
    k = os.environ.get("ANTHROPIC_API_KEY") or ""
    return k if len(k) >= 20 else None


def secret_scan(stage: Path, live_key: str | None = None) -> list[str]:
    hits = []
    live_key = live_key if live_key is not None else _live_key()
    for p in stage.rglob("*"):
        if p.is_file() and (p.suffix in TEXT_SUFFIXES or p.name == ".env.example"):
            try:
                text = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            if SECRET_RE.search(text) or (live_key and live_key in text):
                hits.append(str(p.relative_to(stage)))
        if p.is_file() and p.name.startswith(".env") and p.name != ".env.example":
            hits.append(str(p.relative_to(stage)))
    return hits


def stage(run_id: str | None, stage_dir: Path, root: Path = ROOT) -> list[str]:
    """Build stage_dir from scratch. Returns warnings (missing reports, etc.)."""
    code = root / "code"
    warnings = []
    if stage_dir.exists():
        if stage_dir.name != "submission-stage" and not str(stage_dir).startswith(tempfile.gettempdir()):
            raise SystemExit(f"refusing to delete {stage_dir}: not a submission-stage folder")
        shutil.rmtree(stage_dir)
    stage_dir.mkdir(parents=True)
    _copy_tree(code, stage_dir / "code")
    if run_id:
        run_dir = code / "runs" / run_id
        if not run_dir.is_dir():
            raise SystemExit(f"no run directory {run_dir}")
        shutil.copytree(run_dir, stage_dir / "code" / "runs" / run_id,
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    else:
        warnings.append("no --run given: the scored run's traces are not staged")
    for src, dst in ((code / "README.md", "README.md"), (code / "requirements.txt", "requirements.txt"),
                     (root / ".env.example", ".env.example")):
        if src.exists():
            shutil.copy2(src, stage_dir / dst)
        else:
            warnings.append(f"missing {src.relative_to(root)}")
    (stage_dir / "evaluation").mkdir()
    for name in ("evaluation.md", "usage_report.md"):
        src = root / "evaluation" / name
        if src.exists():
            shutil.copy2(src, stage_dir / "evaluation" / name)
        else:
            warnings.append(f"missing evaluation/{name} (run verdicts.py / the API run first)")
    (stage_dir / "schema_map").mkdir()
    for name in DESIGN_DOCS:
        src = root / "schema_map" / name
        if src.exists():
            shutil.copy2(src, stage_dir / "schema_map" / name)
    hits = secret_scan(stage_dir)
    if hits:
        shutil.rmtree(stage_dir)
        raise SystemExit(f"SECRET SCAN FAILED, nothing staged: {hits}")
    return warnings


def build_zip(stage_dir: Path, zip_path: Path) -> Path | None:
    """A fresh archive of the stage folder's contents (no enclosing folder). An earlier code.zip is moved aside."""
    moved = None
    if zip_path.exists():
        moved = zip_path.with_name(f"{zip_path.stem}.prev-{time.strftime('%Y%m%d-%H%M%S')}.zip")
        zip_path.rename(moved)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(stage_dir.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(stage_dir).as_posix())
    return moved


def verify_zip(zip_path: Path) -> dict:
    with tempfile.TemporaryDirectory(prefix="codezip-check-") as tmp:
        with zipfile.ZipFile(zip_path) as z:
            names = z.namelist()
            z.extractall(tmp)
        missing = [r for r in REQUIRED if not (Path(tmp) / r).is_file()]
        nested = [n for n in names if n.lower().endswith(".zip")]
        dataset = [n for n in names if n.startswith("dataset/")]
    return {"files": len(names), "bytes": zip_path.stat().st_size, "missing_required": missing,
            "nested_archives": nested, "dataset_files": dataset,
            "runs": sorted({n.split("/")[2] for n in names if n.startswith("code/runs/") and n.count("/") >= 3})}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--run", help="the run that produced the submitted output.csv")
    ap.add_argument("--no-zip", action="store_true")
    a = ap.parse_args(argv)
    stage_dir = ROOT / "submission-stage"
    warnings = stage(a.run, stage_dir)
    for w in warnings:
        print("WARNING:", w)
    print(f"staged: {stage_dir}")
    if a.no_zip:
        return
    moved = build_zip(stage_dir, ROOT / "code.zip")
    if moved:
        print(f"earlier archive moved aside: {moved.name}")
    report = verify_zip(ROOT / "code.zip")
    print(report)
    if report["missing_required"] or report["nested_archives"] or report["dataset_files"]:
        sys.exit("code.zip check FAILED")
    print(f"code.zip OK: {ROOT / 'code.zip'}")


if __name__ == "__main__":
    main()
