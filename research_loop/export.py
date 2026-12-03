#!/usr/bin/env python3
"""Export the research loop (host/rloop, the adapted ai-research-loop template) into this tracked folder.

The live loop stays in host/rloop (untracked). The loop template is a private repository, so only the RECORDS are exported:
  charter, research overview, history, escalations, the knowledge ledger (claims, graveyard, literature, threads),
  process changelog / directives / retros / digests, reviews, experiment designs and reports (never results/ or code),
  pilot READMEs and the per-iteration model documents. No engine code, prompts, tests, tools, config or patches.
Server names, addresses and home paths are rewritten (private map: host/rloop/process/export_private.json, untracked).
Usage (from the repo root):  python3 research_loop/export.py   then   git add -f research_loop
"""
import json, re, shutil, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SRC = REPO / "host" / "rloop"
DST = REPO / "research_loop"
KEEP = {"export.py"}

# Private names (servers, user, ssh files) are read from an untracked file so they never appear in git:
# host/rloop/process/export_private.json = [[regex, replacement], ...]
SUBS = [(re.compile(a, re.I), b) for a, b in json.loads((SRC / "process" / "export_private.json").read_text())]
SUBS += [(re.compile(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"), "<ip>"), (re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "<email>")]
TEXT = {".py", ".md", ".json", ".jsonl", ".yaml", ".yml", ".txt", ".sh", ".mmd", ".toml", ".patch", ".lock"}


def _clean(text: str) -> str:
    for pat, rep in SUBS:
        text = pat.sub(rep, text)
    return text


def wanted(rel: Path) -> bool:
    """Records only (user 12-03: the template is a private repo, so its engine, prompts, tests, tools, config and
    upstream patches stay out of git). Kept: what the loop found and decided, and why."""
    parts, name = rel.parts, rel.name
    if any(p in ("__pycache__", "results", "requests", "attempts", "upstream", "code") for p in parts):
        return False
    if name.endswith((".log", ".orig", ".rej", ".bridgebug", ".done", ".pyc", ".lock")) or "PROMPT" in name:
        return False
    if rel.suffix not in (".md", ".jsonl", ".json", ".mmd"):
        return False
    top = parts[0]
    if len(parts) == 1:
        return name in ("CHARTER.md", "RESEARCH.md", "HISTORY.md", "ESCALATIONS.md")
    if top == "process":
        return name in ("CHANGELOG.md", "directives.md") or (parts[1] in ("retros", "digests") and name.endswith(".md")
                                                               and not name.endswith(".raw.md"))
    if top == "knowledge":
        return name != "SCHEMA.md" and name != "prereg_locks.jsonl"
    if top == "pilots":
        return name.endswith(".md") and name != "ideation_prompt.md"
    if top == "experiments":
        return name.endswith(".md") or name in ("concept.mmd", "origin.json", "audit.json")
    return top in ("review", "iterations", "history") and rel.suffix == ".md"


def main() -> None:
    if not SRC.is_dir():
        sys.exit(f"no loop at {SRC}")
    for p in DST.iterdir():  # rebuild from scratch so deleted files disappear
        if p.name not in KEEP:
            shutil.rmtree(p) if p.is_dir() else p.unlink()
    n = 0
    for f in sorted(SRC.rglob("*")):
        rel = f.relative_to(SRC)
        if not f.is_file() or not wanted(rel):
            continue
        out = DST / Path(*[_clean(x) for x in rel.parts])
        out.parent.mkdir(parents=True, exist_ok=True)
        text = f.read_text(encoding="utf-8", errors="replace")
        text = _clean(text)
        out.write_text(text, encoding="utf-8")
        if f.stat().st_mode & 0o111:
            out.chmod(0o755)
        n += 1
    left = [str(p.relative_to(DST)) for p in DST.rglob("*") if p.is_file() and p.name != "export.py"
            and any(pat.search(p.read_text(encoding="utf-8", errors="replace")) for pat, _ in SUBS[:-2])]
    print(f"exported {n} files to {DST.relative_to(REPO)}; files still naming servers/users: {left[:10] or 'none'}")


if __name__ == "__main__":
    main()
