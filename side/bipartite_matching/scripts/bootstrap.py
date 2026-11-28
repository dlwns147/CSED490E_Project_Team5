#!/usr/bin/env python3
"""Recreate this lab's local dependencies and frozen data on Ubuntu/WSL."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]

def run(args,cwd=ROOT):
    print("+ "+" ".join(map(str,args)),flush=True)
    subprocess.run(list(map(str,args)),cwd=cwd,check=True)

def sha(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f,"sha256").hexdigest()

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--with-model",action="store_true",
                        help="Also install the pinned Ollama runtime and download the pinned model.")
    args=parser.parse_args()
    if sys.platform!="linux" or sys.version_info<(3,12):
        parser.error("Use Python 3.12+ inside Ubuntu/WSL.")
    for tool in ["git","g++"]:
        if not shutil.which(tool): parser.error("Missing required tool: "+tool)
    pins=json.loads((ROOT/"configs/sources.json").read_text())
    venv=ROOT/".venv"
    if not (venv/"bin/python").exists():
        run([sys.executable,"-m","venv",venv])
    python=venv/"bin/python"
    run([python,"-m","pip","install","-r",ROOT/"requirements.txt"])
    upstream=ROOT/"vendor/library-checker-problems"
    upstream.parent.mkdir(exist_ok=True)
    if not upstream.exists():
        run(["git","clone","--depth","1","--filter=blob:none","--sparse",pins["dataset"]["url"],upstream])
        current=subprocess.check_output(["git","-C",str(upstream),"rev-parse","HEAD"],text=True).strip()
        if current!=pins["dataset"]["commit"]:
            run(["git","fetch","--depth","1","origin",pins["dataset"]["commit"]],cwd=upstream)
            run(["git","checkout","--detach",pins["dataset"]["commit"]],cwd=upstream)
        run(["git","sparse-checkout","set","common","graph/bipartitematching"],cwd=upstream)
    current=subprocess.check_output(["git","-C",str(upstream),"rev-parse","HEAD"],text=True).strip()
    if current!=pins["dataset"]["commit"]:
        raise SystemExit("Existing vendor revision differs from the pin; inspect it before changing it.")
    tools=ROOT/"tools";tools.mkdir(exist_ok=True)
    bwrap=tools/"bubblewrap/usr/bin/bwrap"
    package=pins["bubblewrap"]
    if not bwrap.exists():
        for name in ["apt-get","dpkg-deb"]:
            if not shutil.which(name): raise SystemExit("Ubuntu package tool missing: "+name)
        deb=tools/package["filename"]
        if not deb.exists():
            run(["apt-get","download","bubblewrap="+package["version"]],cwd=tools)
        if sha(deb)!=package["sha256"]:
            raise SystemExit("Bubblewrap package checksum mismatch.")
        run(["dpkg-deb","-x",deb,tools/"bubblewrap"])
    if sha(bwrap)!=package["binary_sha256"]:
        raise SystemExit("Bubblewrap binary differs from the pinned package.")
    run([python,upstream/"generate.py","-p","bipartitematching"])
    run([python,ROOT/"scripts/prepare_data.py"])
    if args.with_model:
        binary=tools/"ollama/bin/ollama"
        if not binary.exists():
            run([python,ROOT/"scripts/install_runtime.py"])
        if sha(binary)!=pins["ollama_binary_sha256"]:
            raise SystemExit("Ollama binary differs from the pinned runtime.")
        run([python,ROOT/"scripts/local_model.py","pull"])
        request=json.loads((ROOT/"configs/model.json").read_text())
        expected=json.loads((ROOT/"configs/model-lock.json").read_text())["model"]
        from urllib.request import urlopen
        with urlopen("http://127.0.0.1:11435/api/tags",timeout=10) as response:
            actual=json.load(response)
        matching=next((m for m in actual["models"] if m["name"]==request["model"]),None)
        if matching is None or matching["digest"]!=expected["digest"]:
            raise SystemExit("Downloaded model digest differs from model-lock.json. Do not start comparisons until reviewed.")
    run([python,ROOT/"scripts/doctor.py"])
    print("Ready. Read README.md before running experiments.")

if __name__=="__main__":
    main()
