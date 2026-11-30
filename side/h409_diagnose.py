"""Download public HAGeo-409 and diagnose figure building, without proof search.

Run from the repository root using its .venv Python:
  python side/h409_diagnose.py prepare
  python side/h409_diagnose.py run --seeds 0,1,2 --timeout 30

All inputs and results go under ignored side/local/h409_public/.
These public inputs are not the team's frozen evaluation kit.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import time
import traceback
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
LOCAL = ROOT / "side/local/h409_public"
REPO = "HAGeo-IMO/HAGeo-409"
TARGETS = (
    "1999USAMOp6", "2014ARMOg9p6", "2017ARMOg9p2", "2019RMMp2",
    "2007USATSTp5", "2015USATSTp6", "2019KoMaLA736", "2020POGCHAMPp2",
)
CONTROL = "a b c = triangle a b c; m = midpoint m b c ? coll m b c"


class FigureDeadline(BaseException):
    """Escape library retry loops that catch Exception."""


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def definitions():
    from newclid.configs import default_defs_path
    from newclid.defs.definition import Definition
    return Definition.to_dict(Definition.from_txt_file(default_defs_path()))


def normalize(raw, defs):
    """Only add omitted output names, as described in PREREG_SIDE.
    Never rename a construction or change a hypothesis/goal.
    Unknown constructions remain unchanged and are reported.
    """
    body, goal = raw.strip().split(" ? ", 1)
    converted, issues, edits = [], [], []
    for index, clause in enumerate(body.split(";")):
        lhs, rhs = clause.strip().split("=", 1)
        points = lhs.split()
        items = []
        for text in rhs.split(","):
            name, *args = text.split()
            before = list(args)
            if name not in defs:
                issues.append({"clause": index + 1, "construction": name,
                               "reason": "unknown construction"})
            else:
                expected = len(defs[name].construction.args)
                if len(args) != expected:
                    if expected - len(args) == len(points):
                        args = points + args
                    else:
                        raise ValueError(f"clause {index + 1}: {name}: {len(args)} args, expected {expected}")
            if args != before:
                edits.append({"clause": index + 1, "construction": name,
                              "before": before, "after": args})
            items.append(" ".join([name, *args]))
        converted.append(" ".join(points) + " = " + ", ".join(items))
    return "; ".join(converted) + " ? " + goal, issues, edits


def prepare(args):
    import pyarrow.parquet as pq
    LOCAL.mkdir(parents=True, exist_ok=True)
    if args.revision:
        revision = args.revision
    else:
        with urllib.request.urlopen(f"https://huggingface.co/api/datasets/{REPO}", timeout=60) as response:
            revision = json.load(response)["sha"]
    url = f"https://huggingface.co/datasets/{REPO}/resolve/{revision}/HAGeo-409.parquet"
    with urllib.request.urlopen(url, timeout=60) as response:
        data = response.read()
    path = LOCAL / "HAGeo-409.parquet"
    path.write_bytes(data)
    public = pq.read_table(path).to_pylist()
    assert len(public) == 409 and len({r["Problem_ID"] for r in public}) == 409
    assert set(TARGETS) <= {r["Problem_ID"] for r in public}
    defs = definitions()
    rows = []
    for source in public:
        dsl, issues, edits = normalize(source["AlphaGeometry"], defs)
        assert normalize(dsl, defs)[0] == dsl, "normalization must be idempotent"
        rows.append({"id": source["Problem_ID"], "sample": 0,
                     "difficulty": float(source["Difficulty_Score"]),
                     "dsl": dsl, "source_alpha_geometry": source["AlphaGeometry"],
                     "normalization_edits": edits, "normalization_issues": issues})
    for name, selected in [("rows.jsonl", rows),
                           ("targets.jsonl", [r for r in rows if r["id"] in TARGETS])]:
        (LOCAL / name).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in selected),
                                 encoding="utf-8")
    metadata = {
        "source": f"https://huggingface.co/datasets/{REPO}",
        "revision": revision, "url": url, "sha256": hashlib.sha256(data).hexdigest(),
        "bytes": len(data), "downloaded_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version, "rows": len(rows),
        "git_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "packages": {n: importlib.metadata.version(n)
                     for n in ["newclid", "numpy", "scipy", "sympy", "pyarrow", "pandas"]},
        "note": "Public dataset plus arity-only normalization; not the team's frozen kit.",
    }
    write_json(LOCAL / "source.json", metadata)
    (LOCAL / "environment.txt").write_text(
        subprocess.check_output([sys.executable, "-m", "pip", "freeze"], text=True), encoding="utf-8")
    print(f"Prepared {len(rows)} rows, {len(TARGETS)} targets; revision {revision}", flush=True)
    print("Unrecognized constructions:", dict(Counter(
        issue["construction"] for r in rows for issue in r["normalization_issues"])), flush=True)


def worker(args):
    rows = [json.loads(line) for line in (LOCAL / "rows.jsonl").read_text().splitlines()]
    row = next((r for r in rows if r["id"] == args.problem_id), None)
    dsl = CONTROL if args.problem_id == "CONTROL" else row[
        "source_alpha_geometry" if args.raw else "dsl"]
    mapping = {}
    if args.variant == "renamed":
        points = [p for clause in dsl.split(" ? ")[0].split(";")
                  for p in clause.split("=")[0].split()]
        mapping = {p: f"pt{i}" for i, p in enumerate(dict.fromkeys(points))}
        dsl = re.sub(r"\b[A-Za-z][A-Za-z0-9_]*\b",
                     lambda match: mapping.get(match.group(), match.group()), dsl)
    result = {"id": args.problem_id, "seed": args.seed, "raw": args.raw,
              "variant": args.variant, "point_renaming": mapping, "dsl": dsl}
    started = time.perf_counter()
    current = {}
    calls, retries, goal_checks = Counter(), Counter(), Counter()

    def deadline(signum, frame):
        signal.setitimer(signal.ITIMER_REAL, 0)
        raise FigureDeadline(f"figure build exceeded {args.limit:g} seconds")

    signal.signal(signal.SIGALRM, deadline)
    signal.setitimer(signal.ITIMER_REAL, args.limit)
    try:
        import numpy as np
        np.random.seed(args.seed)  # Newclid reduce() also uses the legacy global RNG.
        from newclid.proof import Proof
        original = Proof.add_clause

        def traced_add_clause(self, clause, *values, **keywords):
            # Only the diagnostic time budget can interrupt this wrapper.
            if time.perf_counter() - started >= args.limit:
                deadline(None, None)
            current["clause"] = str(clause)
            current["points"] = list(clause.points)
            current["constructions"] = [str(c) for c in clause.constructions]
            calls[str(clause)] += 1
            try:
                return original(self, clause, *values, **keywords)
            except Exception as error:
                retries[(str(clause), type(error).__name__)] += 1
                raise

        Proof.add_clause = traced_add_clause
        import newclid.proof as proof_module
        original_numerical_check = proof_module.check_numerical
        expected_goal = tuple(dsl.split(" ? ", 1)[1].split())

        def traced_numerical_check(statement):
            value = original_numerical_check(statement)
            key = (statement.predicate.value, *[getattr(x, "name", str(x)) for x in statement.args])
            if key == expected_goal:
                goal_checks["true" if value else "false"] += 1
            return value

        proof_module.check_numerical = traced_numerical_check
        import geo_closure
        if args.variant == "no-goal":
            from newclid import GeometricSolverBuilder
            from newclid.defs.clause import Construction
            from newclid.statements.statement import Statement
            from newclid.numerical.check import check_numerical
            solver = GeometricSolverBuilder(seed=args.seed, no_goal=True).load_problem_from_txt(
                dsl, translate=False).build()
            goal = Construction.from_txt(dsl.split(" ? ", 1)[1])
            goal_args = solver.proof_state.map_construction_args_to_objects(goal)
            holds = bool(check_numerical(Statement(goal.name, goal_args)))
            result.update(status="ok", point_count=len(solver.proof_state.symbols_graph.all_points()),
                          goal_holds_numerically=holds)
        else:
            names, coords, facts, goals = geo_closure.figure(dsl, seed=args.seed)
            result.update(status="ok", point_count=len(names), fact_count=len(facts), goals=goals)
    except (Exception, FigureDeadline) as error:
        signal.setitimer(signal.ITIMER_REAL, 0)
        frames = []
        tb = error.__traceback__
        while tb:
            frame = tb.tb_frame
            if "newclid" in frame.f_code.co_filename:
                selected = {}
                for key in ("name", "cname", "mapping"):
                    if key in frame.f_locals:
                        selected[key] = repr(frame.f_locals[key])[:3000]
                frames.append({"file": frame.f_code.co_filename, "line": tb.tb_lineno,
                               "function": frame.f_code.co_name, "details": selected})
            tb = tb.tb_next
        result.update(status="timeout" if isinstance(error, FigureDeadline) else "error",
                      error_type=type(error).__name__, error=str(error),
                      active_clause=current.copy(), frames=frames,
                      traceback=traceback.format_exc())
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    result["timeout_seconds"] = args.limit
    result["goal_checks"] = dict(goal_checks)
    result["clause_calls"] = dict(calls)
    result["clause_exceptions"] = [{"clause": clause, "type": kind, "count": count}
                                 for (clause, kind), count in retries.items()]
    result["seconds"] = round(time.perf_counter() - started, 6)
    write_json(Path(args.result), result)
    print(json.dumps({k: result[k] for k in ("id", "seed", "status", "seconds")}), flush=True)


def run(args):
    if not (LOCAL / "rows.jsonl").exists():
        raise SystemExit("Run prepare first.")
    seeds = [int(value) for value in args.seeds.split(",")]
    selected = args.ids.split(",") if args.ids else list(TARGETS)
    if not set(selected) <= set(TARGETS):
        raise SystemExit("--ids must select IDs from the eight documented targets")
    label = "diagnostics" + ("_raw" if args.raw else "")
    if args.variant != "original":
        label += "_" + args.variant
    out = LOCAL / label
    out.mkdir(exist_ok=True)
    jobs = [("CONTROL", 0)] + [(problem_id, seed) for problem_id in selected for seed in seeds]
    results = []
    for problem_id, seed in jobs:
        stem = f"{problem_id}_s{seed}"
        target = out / f"{stem}.json"
        command = [sys.executable, str(Path(__file__).resolve()), "_worker",
                   "--problem-id", problem_id, "--seed", str(seed), "--result", str(target),
                   "--limit", str(args.timeout), "--variant", args.variant]
        if args.raw:
            command.append("--raw")
        env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
        try:
            completed = subprocess.run(command, cwd=ROOT, env=env, capture_output=True,
                                       text=True, timeout=args.timeout + 5)
            (out / f"{stem}.log").write_text(completed.stdout + completed.stderr, encoding="utf-8")
            if completed.returncode:
                result = {"id": problem_id, "seed": seed, "status": "worker_error",
                          "returncode": completed.returncode, "stderr": completed.stderr}
                write_json(target, result)
            else:
                result = json.loads(target.read_text())
        except subprocess.TimeoutExpired as error:
            result = {"id": problem_id, "seed": seed, "status": "timeout",
                      "timeout_seconds": args.timeout}
            write_json(target, result)
        results.append(result)
        clause = result.get("active_clause", {}).get("clause", "")
        print(f"{problem_id} seed={seed}: {result['status']} "
              f"{result.get('error_type', '')} {result.get('error', '')} | {clause}", flush=True)
    write_json(out / "summary.json", results)
    # Errors in these eight inputs are diagnostic findings; the positive control must work.
    if results[0]["status"] != "ok":
        raise SystemExit("Positive control failed: inspect the environment before interpreting target errors.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    fetch = commands.add_parser("prepare")
    fetch.add_argument("--revision", help="Hugging Face dataset commit to reproduce")
    execute = commands.add_parser("run")
    execute.add_argument("--seeds", default="0,1,2")
    execute.add_argument("--timeout", type=float, default=30)
    execute.add_argument("--ids", help="Comma-separated subset of the eight target IDs")
    execute.add_argument("--raw", action="store_true")
    execute.add_argument("--variant", choices=["original", "renamed", "no-goal"], default="original",
                         help="Controlled diagnostic variants; no-goal is NOT a successful proof or benchmark result.")
    child = commands.add_parser("_worker", help=argparse.SUPPRESS)
    child.add_argument("--problem-id", required=True)
    child.add_argument("--seed", type=int, required=True)
    child.add_argument("--result", required=True)
    child.add_argument("--raw", action="store_true")
    child.add_argument("--limit", type=float, default=30)
    child.add_argument("--variant", choices=["original", "renamed", "no-goal"], default="original")
    args = parser.parse_args()
    {"prepare": prepare, "run": run, "_worker": worker}[args.command](args)


if __name__ == "__main__":
    main()
