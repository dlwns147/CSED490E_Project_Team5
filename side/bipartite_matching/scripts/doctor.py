#!/usr/bin/env python3
"""Read-only environment and frozen-dataset check."""
import importlib.metadata
import json
from pathlib import Path
import platform
import subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import judge
import local_model
root=judge.ROOT
def cmd(args):
    return subprocess.check_output(args,text=True,stderr=subprocess.STDOUT).strip()
summary={
 "root":str(root),"python":sys.version.split()[0],
 "platform":platform.platform(),
 "compiler":cmd(["g++","--version"]).splitlines()[0],
 "packages":{name:importlib.metadata.version(name) for name in ["colorlog","zstandard"]},
 "upstream_commit":cmd(["git","-C",str(root/"vendor/library-checker-problems"),"rev-parse","HEAD"]),
 "bubblewrap":cmd([str(judge.BWRAP),"--version"]),
 "dataset_counts":{split:len(judge.cases(split)) for split in ["public","dev","evaluation"]},
 "manifest_sha256":judge.digest(root/"data/manifest.json"),
 "gpu":cmd(["nvidia-smi","--query-gpu=name,memory.total","--format=csv,noheader"]),
 "server":local_model.server_status(),
}
print(json.dumps(summary,indent=2,ensure_ascii=False))
