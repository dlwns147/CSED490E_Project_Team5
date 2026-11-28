#!/usr/bin/env python3
"""Run the pinned, project-local Lean or Lake without changing shell profiles."""
import argparse
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "lean"
TOOLCHAIN = ROOT / "tools/lean-4.15.0-linux"
MATHLIB_REV = "9837ca9d65d9de6fad1ef4381750ca688774e608"


def environment():
    """Environment shared by bootstrap, trusted builds, and experiment tooling."""
    env = os.environ.copy()
    env["PATH"] = str(TOOLCHAIN / "bin") + os.pathsep + env.get("PATH", "")
    env["XDG_CACHE_HOME"] = str(ROOT / "tools/lean-cache")
    # Mathlib 4.15's post-update hook invokes elan. This installation uses the
    # official standalone toolchain, so bootstrap fetches the cache explicitly.
    env["MATHLIB_NO_CACHE_ON_UPDATE"] = "1"
    return env


def command(tool, args=()):
    if tool not in ("lake", "lean"):
        raise ValueError("Only the pinned lake and lean executables are supported.")
    executable = TOOLCHAIN / "bin" / tool
    if not executable.is_file():
        raise RuntimeError("Missing Lean runtime. Run .venv/bin/python scripts/bootstrap_lean.py")
    return [str(executable), *map(str, args)]


def run(tool, args=(), **kwargs):
    """Run a trusted project command. Generated proofs must use the isolated experiment checker."""
    kwargs.setdefault("cwd", PROJECT)
    kwargs.setdefault("env", environment())
    return subprocess.run(command(tool, args), **kwargs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tool", choices=["lake", "lean"])
    parser.add_argument("args", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    return run(args.tool, args.args).returncode


if __name__ == "__main__":
    raise SystemExit(main())
