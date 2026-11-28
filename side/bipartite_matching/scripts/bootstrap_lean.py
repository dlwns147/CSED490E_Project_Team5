#!/usr/bin/env python3
"""Install and build the pinned Lean proof environment inside this subproject.

Requires the Python dependencies installed by scripts/bootstrap.py. The Lean 4.15
GitHub release did not publish an asset digest. We verify our recorded archive
SHA256 for reproducibility; it is not an independently authenticated checksum.
No system package, elan installation, or shell-profile change is performed.
"""
import argparse
import hashlib
import json
import platform
from pathlib import Path
import subprocess
import tarfile
import urllib.request

from lean_env import ROOT, PROJECT, TOOLCHAIN, MATHLIB_REV, run

RELEASE = ROOT / "configs/lean-release.json"
LOCK = PROJECT / "lake-manifest.json"


def sha256(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def locked_packages():
    if not LOCK.is_file():
        raise RuntimeError("Missing committed lean/lake-manifest.json; restore it before bootstrap.")
    manifest = json.loads(LOCK.read_text())
    result = {row["name"]: (row.get("url"), row["rev"])
              for row in manifest["packages"]}
    if result.get("mathlib", (None, None))[1] != MATHLIB_REV:
        raise RuntimeError("The Mathlib manifest revision differs from the pinned revision.")
    return result


def download_archive(asset, expected):
    archive = ROOT / "tools" / asset["name"]
    archive.parent.mkdir(parents=True, exist_ok=True)
    if archive.is_file():
        if archive.stat().st_size == asset["size"] and sha256(archive) == expected:
            return archive
        raise RuntimeError(f"Existing archive failed verification: {archive}. Inspect it before replacing.")
    temporary = archive.with_name(archive.name + ".part")
    request = urllib.request.Request(asset["browser_download_url"],
                                     headers={"User-Agent": "Team5-matching-proof-lab"})
    with urllib.request.urlopen(request, timeout=120) as source, temporary.open("wb") as target:
        total = 0
        next_report = 64 * 1024 * 1024
        while chunk := source.read(8 * 1024 * 1024):
            target.write(chunk)
            total += len(chunk)
            if total >= next_report:
                print(f"Downloaded {total // (1024 * 1024)} MiB", flush=True)
                next_report += 64 * 1024 * 1024
    if temporary.stat().st_size != asset["size"] or sha256(temporary) != expected:
        raise RuntimeError(f"Downloaded archive failed the recorded size/hash checks: {temporary}")
    temporary.replace(archive)
    return archive


def install_runtime(archive):
    try:
        import zstandard
    except ImportError as exc:
        raise RuntimeError("Use .venv/bin/python after running scripts/bootstrap.py.") from exc
    # A fresh extraction also restores accidentally changed toolchain files.
    with archive.open("rb") as source:
        with zstandard.ZstdDecompressor().stream_reader(source) as stream:
            with tarfile.open(fileobj=stream, mode="r|") as tar:
                for member in tar:
                    parts = Path(member.name).parts
                    if not parts or parts[0] != TOOLCHAIN.name:
                        raise RuntimeError(f"Unexpected archive path: {member.name}")
                    tar.extract(member, ROOT / "tools", filter="data")


def verify_runtime():
    result = run("lean", ["--version"], check=True, capture_output=True, text=True)
    version = result.stdout.strip()
    if not version.startswith("Lean (version 4.15.0,"):
        raise RuntimeError("Unexpected Lean version: " + version)
    print(version, flush=True)
    return version


def verify_packages(expected):
    if locked_packages() != expected:
        raise RuntimeError("Dependency revisions changed during bootstrap. Inspect the manifest diff.")
    for name, (_, revision) in expected.items():
        package = PROJECT / ".lake/packages" / name
        actual = subprocess.check_output(
            ["git", "-C", str(package), "rev-parse", "HEAD"], text=True).strip()
        if actual != revision:
            raise RuntimeError(f"Dependency {name}: expected {revision}, found {actual}")
    print(f"Verified {len(expected)} locked dependency revisions.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true",
                        help="Inspect installed versions and dependency pins without downloading or building.")
    args = parser.parse_args()
    if platform.system() != "Linux" or platform.machine() not in ("x86_64", "AMD64"):
        raise RuntimeError("This pinned runtime targets Linux x86_64, including WSL Ubuntu.")
    release = json.loads(RELEASE.read_text())
    asset = next(row for row in release["assets"]
                 if row["name"] == "lean-4.15.0-linux.tar.zst")
    expected_digest = release["observed_archive_sha256"]
    expected_packages = locked_packages()
    if not args.check_only:
        archive = download_archive(asset, expected_digest)
        install_runtime(archive)
    verify_runtime()
    if not args.check_only:
        # The dependency lock is checked afterward, including all transitive
        # revisions. MATHLIB_NO_CACHE_ON_UPDATE avoids the elan-specific hook.
        run("lake", ["update"], check=True)
    verify_packages(expected_packages)
    if not args.check_only:
        run("lake", ["exe", "cache", "get", "Mathlib/Data/Finset/Card.lean"], check=True)
        run("lake", ["build"], check=True)
    print("Lean environment is ready." if not args.check_only else "Lean environment checks passed.",
          flush=True)


if __name__ == "__main__":
    main()
