#!/usr/bin/env python3
"""C++17 local grading. Gold-aware grading is never an online check."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = ROOT / "vendor/library-checker-problems/graph/bipartitematching"
BWRAP = ROOT / "tools/bubblewrap/usr/bin/bwrap"
COMPILE = ["/usr/bin/g++", "-std=c++17", "-O2", "-pipe", "-fsplit-stack",
           "/work/main.cpp", "-o", "/work/main"]
DEFAULT_LIMITS = {"cpu_seconds": 5, "wall_seconds": 10, "memory_mib": 1024,
                  "stack_mib": 256, "output_mib": 8}

def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()

def sandbox(work, command, cpu=5, wall=10, memory=1024, output=8, stdin=None,
            log_prefix="execute"):
    """No host home, dataset, or network mounts; fresh PID/user namespaces."""
    if not BWRAP.is_file():
        raise RuntimeError("Missing bubblewrap; refusing unsandboxed execution.")
    work = Path(work).resolve()
    args = [str(BWRAP), "--unshare-all", "--die-with-parent", "--new-session",
            "--cap-drop", "ALL", "--clearenv", "--setenv", "PATH", "/usr/bin:/bin",
            "--setenv", "HOME", "/tmp", "--setenv", "TMPDIR", "/tmp",
            "--setenv", "LC_ALL", "C", "--ro-bind", "/usr", "/usr",
            "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib", "/lib",
            "--symlink", "usr/lib64", "/lib64", "--proc", "/proc", "--dev", "/dev",
            "--tmpfs", "/tmp", "--bind", str(work), "/work", "--chdir", "/work",
            "/usr/bin/prlimit", f"--cpu={cpu}:{cpu+1}",
            f"--as={memory*1024*1024}", "--stack=268435456",
            f"--fsize={output*1024*1024}", "--core=0", "--nofile=128", "--nproc=128",
            "--"] + list(command)
    start = time.perf_counter()
    # Parent-only logs: /work is writable by the candidate and must never
    # contain a path that the host later follows for grading.
    with tempfile.TemporaryDirectory(prefix="matching-output-") as log_dir:
        stdout_path = Path(log_dir) / (log_prefix + ".stdout")
        stderr_path = Path(log_dir) / (log_prefix + ".stderr")
        with stdout_path.open("wb") as out, stderr_path.open("wb") as err:
            source = open(stdin, "rb") if stdin is not None else open(os.devnull, "rb")
            with source:
                proc = subprocess.Popen(args, stdin=source, stdout=out, stderr=err,
                                        start_new_session=True)
                timed_out = False
                try:
                    rc = proc.wait(timeout=wall)
                except subprocess.TimeoutExpired:
                    timed_out = True
                    os.killpg(proc.pid, signal.SIGKILL)
                    rc = proc.wait()
        seconds = time.perf_counter() - start
        diagnostic = stderr_path.read_bytes()[:8192].decode("utf-8", errors="replace")
        stdout = stdout_path.read_bytes()
    # Infrastructure errors must never be reported as a model's wrong answer.
    if rc and ("bwrap:" in diagnostic or "prlimit:" in diagnostic):
        raise RuntimeError("Sandbox infrastructure failure: " + diagnostic)
    status = "OK" if rc == 0 else "RUNTIME_ERROR"
    if timed_out or rc in (-signal.SIGXCPU, 128+signal.SIGXCPU):
        status = "TIME_LIMIT"
    if rc in (-signal.SIGXFSZ, 128+signal.SIGXFSZ):
        status = "OUTPUT_LIMIT"
    return {"status": status, "returncode": rc, "wall_seconds": seconds,
            "stderr": diagnostic, "stdout": stdout}

def compile_source(source, work):
    source = Path(source).resolve()
    Path(work, "main.cpp").write_bytes(source.read_bytes())
    return sandbox(work, COMPILE, cpu=30, wall=40, memory=2048, output=64,
                   log_prefix="compile")

def check_output(input_path, candidate_output, answer_path):
    process = subprocess.run([str(UPSTREAM/"checker"), str(input_path),
                              str(candidate_output), str(answer_path)],
                             capture_output=True, timeout=10, text=True)
    if process.returncode not in (0, 1, 2):
        raise RuntimeError(f"Official checker infrastructure failure {process.returncode}: "
                           + process.stderr)
    return {"status": "ACCEPTED" if process.returncode == 0 else "WRONG_ANSWER",
            "checker_returncode": process.returncode,
            "checker_message": (process.stdout + process.stderr).strip()[:4000]}

def cases(split):
    manifest = json.loads((ROOT/"data/manifest.json").read_text())
    selected = [row for row in manifest["cases"] if row["split"] == split]
    if not selected:
        raise RuntimeError(f"No inputs in split {split}; run prepare_data.py first.")
    result = []
    for row in selected:
        inp = (ROOT/row["input"]).resolve()
        gold = (ROOT/row["output"]).resolve()
        if not inp.is_relative_to(ROOT/"data"/split) or gold != inp.with_suffix(".out"):
            raise RuntimeError("Invalid dataset manifest path.")
        if digest(inp) != row["input_sha256"] or digest(gold) != row["output_sha256"]:
            raise RuntimeError(f"Dataset hash mismatch: {inp.name}")
        result.append(inp)
    if set(result) != set((ROOT/"data"/split).glob("*.in")):
        raise RuntimeError("Unexpected inputs outside frozen manifest.")
    return result

def evaluate(source, split, run_id, wall=10, cpu=5):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", run_id):
        raise ValueError("run-id must be a simple filename.")
    selected = cases(split)
    run_dir = ROOT / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=False)
    original_source = Path(source).resolve()
    source = run_dir/"candidate.cpp"
    source.write_bytes(original_source.read_bytes())
    report = {"schema_version": 1, "created_utc": datetime.now(timezone.utc).isoformat(),
              "purpose": "gold-aware evaluation; not feedback by default",
              "source_sha256": digest(source), "split": split,
              "manifest_sha256": digest(ROOT/"data/manifest.json"),
              "checker_sha256": digest(UPSTREAM/"checker"),
              "bubblewrap_sha256": digest(BWRAP),
              "compile_command": COMPILE, "limits": dict(DEFAULT_LIMITS),
              "compiler": subprocess.check_output(["g++", "--version"], text=True).splitlines()[0],
              "cases": []}
    report["limits"].update(cpu_seconds=cpu, wall_seconds=wall)
    with tempfile.TemporaryDirectory(prefix="matching-compile-") as compile_dir:
        compiled = compile_source(source, compile_dir)
        report["compile"] = {k:v for k,v in compiled.items() if k != "stdout"}
        (run_dir/"compile.stderr").write_text(compiled["stderr"])
        if compiled["status"] != "OK":
            report["status"] = "COMPILE_ERROR"
            report["summary"] = {"COMPILE_ERROR": 1}
        else:
            for inp in selected:
                # The candidate cannot persist files across cases or read answer files.
                with tempfile.TemporaryDirectory(prefix="matching-case-") as work:
                    Path(work, "main").write_bytes(Path(compile_dir, "main").read_bytes())
                    Path(work, "main").chmod(0o700)
                    execution = sandbox(work, ["/work/main"], cpu=cpu, wall=wall, stdin=inp)
                    row = {"case": inp.stem, "input_sha256": digest(inp), "answer_sha256": digest(inp.with_suffix(".out")),
                           "status": execution["status"], "wall_seconds": execution["wall_seconds"],
                           "returncode": execution["returncode"], "stderr": execution["stderr"]}
                    output = execution["stdout"]
                    if execution["status"] == "OK":
                        with tempfile.NamedTemporaryFile(prefix="matching-grade-") as submitted:
                            submitted.write(output); submitted.flush()
                            row.update(check_output(inp, submitted.name, inp.with_suffix(".out")))
                    row["output_sha256"] = hashlib.sha256(output).hexdigest()
                    if row["status"] != "ACCEPTED":
                        row["output_excerpt"] = output[:4000].decode("utf-8", errors="replace")
                    report["cases"].append(row)
                    print(f'{inp.stem}: {row["status"]}', flush=True)
            counts = Counter(row["status"] for row in report["cases"])
            report["summary"] = dict(counts)
            report["status"] = "ACCEPTED" if counts.get("ACCEPTED") == len(selected) else "FAILED"
            report["passed"] = counts.get("ACCEPTED", 0)
            report["total"] = len(selected)
    (run_dir/"report.json").write_text(json.dumps(report, indent=2)+"\n")
    print(json.dumps({"report": str(run_dir/"report.json"), "status": report["status"],
                      "summary": report["summary"]}))
    return report

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--split", choices=["public","dev","evaluation"], default="public")
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--wall-seconds", type=float, default=10)
    parser.add_argument("--cpu-seconds", type=int, default=5)
    args=parser.parse_args()
    if args.wall_seconds <= 0 or args.cpu_seconds <= 0:
        parser.error("time limits must be positive")
    result=evaluate(args.source,args.split,args.run_id,args.wall_seconds,args.cpu_seconds)
    raise SystemExit(0 if result["status"]=="ACCEPTED" else 1)

if __name__=="__main__":
    main()
