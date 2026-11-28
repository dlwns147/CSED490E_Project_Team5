#!/usr/bin/env python3
"""Check frozen Lean proof tasks in isolation, then replay their kernel declarations."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import stat
import subprocess
import tempfile
import time

from lean_env import ROOT, PROJECT, TOOLCHAIN

BWRAP = ROOT / "tools/bubblewrap/usr/bin/bwrap"
MAX_PROOF_BYTES = 65536
MAX_OLEAN_BYTES = 64 * 1024 * 1024


def sha256(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def safe_run_id(run_id):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}", run_id):
        raise ValueError("run-id must be 1-80 filename-safe characters.")
    return run_id


def task_by_id(task_id):
    tasks = json.loads((ROOT / "proofs/tasks.json").read_text())["tasks"]
    matches = [task for task in tasks if task["id"] == task_id]
    if len(matches) != 1:
        raise ValueError("Unknown or duplicated task id: " + task_id)
    task = matches[0]
    if task["imports"] != ["MatchingProofs.Basic"] or task["allowed_local_lemmas"]:
        raise ValueError("This checker supports the Basic-only task policy.")
    if not task["declaration"].startswith("theorem candidate "):
        raise ValueError("Unexpected trusted declaration format.")
    return task


def sandbox(work, runner, inputs, command, wall=45):
    """Expose only pinned toolchain/dependency libraries, Basic, and trial files."""
    if not BWRAP.is_file():
        raise RuntimeError("Missing bubblewrap; refusing unsandboxed execution.")
    basic = PROJECT / ".lake/build/lib/MatchingProofs/Basic.olean"
    if not basic.is_file():
        raise RuntimeError("Missing Basic.olean; run scripts/bootstrap_lean.py.")
    if basic.stat().st_mtime < (PROJECT / "MatchingProofs/Basic.lean").stat().st_mtime:
        raise RuntimeError("Basic.lean is newer than its build; rebuild the trusted library.")
    paths = ["/trusted"]
    args = [str(BWRAP), "--unshare-all", "--die-with-parent", "--new-session",
            "--cap-drop", "ALL", "--clearenv", "--setenv", "PATH", "/lean/bin:/usr/bin:/bin",
            "--setenv", "HOME", "/tmp", "--setenv", "TMPDIR", "/tmp",
            "--setenv", "LC_ALL", "C", "--ro-bind", "/usr", "/usr",
            "--symlink", "usr/bin", "/bin", "--symlink", "usr/lib", "/lib",
            "--symlink", "usr/lib64", "/lib64", "--proc", "/proc", "--dev", "/dev",
            "--tmpfs", "/tmp", "--ro-bind", str(TOOLCHAIN), "/lean",
            "--dir", "/trusted", "--dir", "/trusted/MatchingProofs",
            "--ro-bind", str(basic), "/trusted/MatchingProofs/Basic.olean",
            "--ro-bind", str(runner), "/runner", "--ro-bind", str(inputs), "/input",
            "--bind", str(work), "/work", "--chdir", "/work"]
    manifest = json.loads((PROJECT / "lake-manifest.json").read_text())
    for package in manifest["packages"]:
        name = package["name"]
        library = PROJECT / ".lake/packages" / name / ".lake/build/lib"
        if library.is_dir():
            target = "/deps/" + name
            args += ["--ro-bind", str(library), target]
            paths.append(target)
    args += ["--setenv", "LEAN_PATH", ":".join(paths),
             "/usr/bin/prlimit", "--cpu=30:31", "--as=3221225472",
             "--stack=268435456", "--fsize=67108864", "--core=0",
             "--nofile=128", "--nproc=128", "--", *command]
    start = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="lean-proof-logs-") as log_dir:
        stdout = Path(log_dir) / "stdout"
        stderr = Path(log_dir) / "stderr"
        with stdout.open("wb") as out, stderr.open("wb") as err:
            proc = subprocess.Popen(args, stdin=subprocess.DEVNULL, stdout=out,
                                    stderr=err, start_new_session=True)
            timed_out = False
            try:
                rc = proc.wait(timeout=wall)
            except subprocess.TimeoutExpired:
                timed_out = True
                os.killpg(proc.pid, signal.SIGKILL)
                rc = proc.wait()
        output = stdout.read_bytes()[:65536].decode("utf-8", errors="replace")
        diagnostic = stderr.read_bytes()[:65536].decode("utf-8", errors="replace")
    if rc and ("bwrap:" in diagnostic or "prlimit:" in diagnostic):
        raise RuntimeError("Sandbox infrastructure error: " + diagnostic)
    return {"returncode": rc, "wall_seconds": time.monotonic() - start,
            "timed_out": timed_out, "stdout": output, "stderr": diagnostic}


def read_regular_bounded(path, maximum):
    """Never follow candidate-created symlinks or consume unbounded outputs."""
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, "rb") as stream:
        info = os.fstat(stream.fileno())
        if not stat.S_ISREG(info.st_mode) or info.st_size > maximum:
            raise ValueError("Expected a bounded regular file.")
        data = stream.read(maximum + 1)
        if len(data) > maximum:
            raise ValueError("Output exceeds size limit.")
        return data


def resource_limited(step):
    return step["timed_out"] or step["returncode"] in (
        -signal.SIGXCPU, 128 + signal.SIGXCPU,
        -signal.SIGKILL, 128 + signal.SIGKILL,
        -signal.SIGXFSZ, 128 + signal.SIGXFSZ)


def policy_error(proof):
    if len(proof.encode()) > MAX_PROOF_BYTES:
        return "Proof body exceeds 64 KiB."
    # This conservative surface policy reduces executable elaborator features.
    # It is not the soundness check: full-term parsing and a fresh kernel replay
    # with an exact expected type and axiom audit are mandatory below.
    forbidden = r"\b(run_tac|run_elab|native_decide|unsafe|implemented_by|set_option|elab|IO|Lean)\b"
    match = re.search(forbidden, proof)
    if match:
        return "Unsupported proof feature: " + match.group(0)
    return None


def check(task_id, source, run_id):
    safe_run_id(run_id)
    task = task_by_id(task_id)
    out = ROOT / "runs/proofs" / run_id
    out.mkdir(parents=True, exist_ok=False)
    report = {
        "schema_version": 1, "created_utc": datetime.now(timezone.utc).isoformat(),
        "task": task, "run_id": run_id, "status": "running",
        "limits_per_stage": {"cpu_seconds": 30, "wall_seconds": 45,
                             "memory_mib": 3072, "file_mib": 64},
        "reference_module_available": False, "steps": {},
    }
    start = time.monotonic()
    try:
        try:
            proof_bytes = read_regular_bounded(Path(source), MAX_PROOF_BYTES)
            (out / "candidate.leanproof").write_bytes(proof_bytes)
            proof = proof_bytes.decode("utf-8")
        except (ValueError, UnicodeDecodeError, OSError) as exc:
            report.update(status="INPUT_REJECTED", reason=str(exc))
            return report
        fingerprints = {
            "proof": out / "candidate.leanproof",
            "manifest": ROOT / "proofs/tasks.json",
            "basic_source": PROJECT / "MatchingProofs/Basic.lean",
            "basic_olean": PROJECT / ".lake/build/lib/MatchingProofs/Basic.olean",
            "audit_source": PROJECT / "ProofAudit.lean",
            "lake_manifest": PROJECT / "lake-manifest.json",
            "lean_binary": TOOLCHAIN / "bin/lean",
            "bubblewrap": BWRAP, "checker_source": Path(__file__),
        }
        report.update({key + "_sha256": sha256(path) for key, path in fingerprints.items()})
        rejection = policy_error(proof)
        if rejection:
            report.update(status="POLICY_REJECTED", reason=rejection)
            return report
        with tempfile.TemporaryDirectory(prefix="lean-proof-runner-") as r, \
             tempfile.TemporaryDirectory(prefix="lean-proof-input-") as i, \
             tempfile.TemporaryDirectory(prefix="lean-proof-compile-") as w:
            runner, inputs, work = Path(r), Path(i), Path(w)
            (runner / "ProofAudit.lean").write_bytes((PROJECT / "ProofAudit.lean").read_bytes())
            (inputs / "body.leanproof").write_bytes(proof_bytes)
            (inputs / "declaration.txt").write_text(task["declaration"])
            parse = sandbox(work, runner, inputs, [
                "/lean/bin/lean", "-j1", "--run", "/runner/ProofAudit.lean",
                "parse", "/input/body.leanproof"])
            report["steps"]["parse"] = parse
            if parse["returncode"] != 0:
                report["status"] = "RESOURCE_LIMIT" if resource_limited(parse) else "PARSE_REJECTED"
                return report
            # The trusted parser has consumed exactly one complete term. It may
            # contain comments, but cannot append top-level Lean commands.
            (runner / "Candidate.lean").write_text(
                "import MatchingProofs.Basic\n\n" + task["declaration"] + " :=\n" + proof)
            compiled = sandbox(work, runner, inputs, [
                "/lean/bin/lean", "-j1", "--root=/runner", "-DmaxHeartbeats=400000",
                "-o", "/work/Candidate.olean", "/runner/Candidate.lean"])
            report["steps"]["compile"] = compiled
            if compiled["returncode"] != 0:
                report["status"] = "RESOURCE_LIMIT" if resource_limited(compiled) else "ELABORATION_FAILED"
                return report
            artifact = read_regular_bounded(work / "Candidate.olean", MAX_OLEAN_BYTES)
            (inputs / "Candidate.olean").write_bytes(artifact)
            report["candidate_olean_sha256"] = hashlib.sha256(artifact).hexdigest()
            # Fresh process and empty writable directory. The audit reads module
            # data without importing/executing candidate initialization code.
            with tempfile.TemporaryDirectory(prefix="lean-proof-audit-") as a:
                audited = sandbox(Path(a), runner, inputs, [
                    "/lean/bin/lean", "-j1", "--run", "/runner/ProofAudit.lean",
                    "audit", "/input/Candidate.olean", "/input/declaration.txt"])
            report["steps"]["audit"] = audited
            report["status"] = ("ACCEPTED" if audited["returncode"] == 0
                                and "PROOF_AUDIT_OK" in audited["stdout"]
                                else "RESOURCE_LIMIT" if resource_limited(audited) else "KERNEL_AUDIT_REJECTED")
            return report
    except Exception as exc:
        report.update(status="INFRASTRUCTURE_ERROR", error=str(exc))
        raise
    finally:
        report["wall_seconds"] = time.monotonic() - start
        (out / "report.json").write_text(json.dumps(report, indent=2) + "\n")
        print(json.dumps({"task": task_id, "status": report["status"],
                          "report": str(out / "report.json"),
                          "wall_seconds": report["wall_seconds"]}), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    commands = p.add_subparsers(dest="command", required=True)
    commands.add_parser("list")
    check_p = commands.add_parser("check")
    check_p.add_argument("--task", required=True)
    check_p.add_argument("--source", type=Path, required=True)
    check_p.add_argument("--run-id", required=True)
    suite = commands.add_parser("reference-suite")
    suite.add_argument("--run-prefix", required=True)
    a = p.parse_args()
    if a.command == "list":
        for task in json.loads((ROOT / "proofs/tasks.json").read_text())["tasks"]:
            print(task["id"], task["split"], task["status"])
        return 0
    if a.command == "check":
        result = check(a.task, a.source, a.run_id)
        return 0 if result["status"] == "ACCEPTED" else 1
    results = []
    for task in json.loads((ROOT / "proofs/tasks.json").read_text())["tasks"]:
        if task["reference_file"]:
            results.append(check(task["id"], ROOT / task["reference_file"],
                                 a.run_prefix + "-" + task["id"]))
    return 0 if all(r["status"] == "ACCEPTED" for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
