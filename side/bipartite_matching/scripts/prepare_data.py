#!/usr/bin/env python3
"""Prepare reproducible matching data; never use evaluation cases as repair feedback."""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import random
import subprocess
import tempfile
import tomllib

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = ROOT / "vendor/library-checker-problems"
PROBLEM = UPSTREAM / "graph/bipartitematching"
EXPECTED_COMMIT = "5994acc0f088a2fe84e8cc854a671053a9bfbaf6"

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def command(args, **kwargs):
    return subprocess.run(args, check=True, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=30, **kwargs)

def tiny_optimum(left: int, right: int, edges: list[tuple[int, int]]) -> int:
    """Exhaustively enumerate possible used-right-vertex masks, processing each left vertex."""
    adjacency = [[] for _ in range(left)]
    for a, b in edges:
        adjacency[a].append(b)
    masks = {0}
    for neighbors in adjacency:
        next_masks = set(masks)  # This left vertex may remain unmatched.
        for mask in masks:
            for b in neighbors:
                if not (mask >> b) & 1:
                    next_masks.add(mask | (1 << b))
        masks = next_masks
    return max(mask.bit_count() for mask in masks)

def serialize(left, right, edges):
    assert left >= 1 and right >= 1 and edges
    assert len(edges) == len(set(edges))
    assert all(0 <= a < left and 0 <= b < right for a,b in edges)
    return (f"{left} {right} {len(edges)}\n" +
            "".join(f"{a} {b}\n" for a,b in edges)).encode()

def development_cases():
    manuals = [
        ("single_edge", 1, 1, [(0,0)]),
        ("greedy_trap", 2, 2, [(0,0),(0,1),(1,0)]),
        ("multiple_optima", 2, 2, [(0,0),(0,1),(1,0),(1,1)]),
        ("left_star", 1, 7, [(0,b) for b in range(7)]),
        ("right_star", 7, 1, [(a,0) for a in range(7)]),
        ("isolated_vertices", 7, 7, [(0,0),(2,3)]),
        ("disjoint_components", 6, 6, [(0,0),(1,0),(1,1),(3,3),(4,3),(4,4)]),
        ("augmenting_chain", 7, 7, [(i,i) for i in range(6)] +
            [(i,i+1) for i in range(6)] + [(6,0)]),
    ]
    for name,l,r,edges in manuals:
        yield name, l,r,edges, {"kind":"manual", "name":name, "seed":None}
    for i in range(32):
        seed = 41000+i
        rng = random.Random(seed)
        l,r = rng.randint(1,7),rng.randint(1,7)
        probability = [0.15,0.35,0.65,0.9][i%4]
        edges = [(a,b) for a in range(l) for b in range(r)
                 if rng.random() < probability]
        if not edges:
            edges = [(rng.randrange(l),rng.randrange(r))]
        rng.shuffle(edges)
        yield f"random_{i:02d}",l,r,edges, {
            "kind":"python_random", "name":"tiny_bernoulli_v1", "seed":seed,
            "edge_probability":probability, "left_right_range":[1,7],
        }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true",
                        help="Explicitly replace a previously frozen manifest if its contents change.")
    args = parser.parse_args()
    revision = command(["git","-C",str(UPSTREAM),"rev-parse","HEAD"]).stdout.decode().strip()
    if revision != EXPECTED_COMMIT:
        raise SystemExit(f"Upstream commit differs from pinned commit: {revision}")
    command(["git","-C",str(UPSTREAM),"diff","--exit-code","HEAD","--",
             "common","graph/bipartitematching","generate.py","toml.py"])
    info = tomllib.loads((PROBLEM/"info.toml").read_text())
    official = []
    for group in info["tests"]:
        for seed in range(group["number"]):
            name = f"{Path(group['name']).stem}_{seed:02d}"
            official.append((name,group["name"],seed))
    if len(official) != 44:
        raise SystemExit("Unexpected official case count for the pinned source")
    for name,_,_ in official:
        for extension,folder in [("in","in"),("out","out")]:
            if not (PROBLEM/folder/f"{name}.{extension}").is_file():
                raise SystemExit("Official data missing. Run upstream generate.py -p bipartitematching first.")
    if not (PROBLEM/"verifier").is_file():
        command(["g++","-std=c++17","-O2","-I",str(UPSTREAM/"common"),
                 str(PROBLEM/"verifier.cpp"),"-o",str(PROBLEM/"verifier")])
    for binary in ["checker","sol/correct"]:
        if not (PROBLEM/binary).is_file():
            raise SystemExit(f"Required upstream executable missing: {binary}")
    data_root = ROOT/"data"
    data_root.mkdir(exist_ok=True)
    records, files = [], {}
    with tempfile.TemporaryDirectory(prefix=".prepare-",dir=data_root) as tmpname:
        tmp = Path(tmpname)
        def add(name,split,input_data,output_data,generator,oracle=None):
            left,right,edge_count = map(int,input_data.splitlines()[0].split())
            command([str(PROBLEM/"verifier")],input=input_data)
            inp,out=tmp/"case.in",tmp/"case.out"
            inp.write_bytes(input_data); out.write_bytes(output_data)
            command([str(PROBLEM/"checker"),str(inp),str(out),str(out)])
            k = int(output_data.split()[0])
            if oracle is not None and k != oracle:
                raise RuntimeError(f"Independent oracle disagrees for {name}: {k} != {oracle}")
            input_path=f"data/{split}/{name}.in"
            output_path=f"data/{split}/{name}.out"
            files[input_path]=input_data; files[output_path]=output_data
            records.append({
                "id":name,"split":split,"input":input_path,"output":output_path,
                "input_sha256":sha(input_data),"output_sha256":sha(output_data),
                "left":left,"right":right,"edges":edge_count,
                "optimum_size":k,"generator":generator,
                "independent_tiny_oracle_checked":oracle is not None,
            })
        for name,gen,seed in official:
            split="public" if name=="example_00" else "evaluation"
            add(name,split,(PROBLEM/"in"/f"{name}.in").read_bytes(),
                (PROBLEM/"out"/f"{name}.out").read_bytes(),
                {"kind":"upstream","name":gen,"seed":seed,
                 "note":"Registered upstream seed/index; some generators ignore their seed."})
        for name,l,r,edges,gen in development_cases():
            input_data=serialize(l,r,edges)
            output_data=command([str(PROBLEM/"sol/correct")],input=input_data).stdout
            add(name,"dev",input_data,output_data,gen,tiny_optimum(l,r,edges))
    records.sort(key=lambda item:(item["split"],item["id"]))
    manifest={
        "schema_version":1,
        "source":{
            "repository":"https://github.com/yosupo06/library-checker-problems",
            "commit":revision,"problem":"graph/bipartitematching",
            "official_time_limit_seconds":info["timelimit"],
            "problem_spec_sha256":sha((PROBLEM/"task.md").read_bytes()),
            "reference_binary_sha256":sha((PROBLEM/"sol/correct").read_bytes()),
            "checker_binary_sha256":sha((PROBLEM/"checker").read_bytes()),
            "python_version":command(["python3","--version"]).stdout.decode().strip(),
            "compiler_version":command(["g++","--version"]).stdout.decode().splitlines()[0],
        },
        "split_policy":{
            "public":"Official example; may be included in the LLM prompt.",
            "dev":"Forty small development cases; may be used to develop checks and provide repair feedback.",
            "evaluation":"Other 43 official cases; reserved from repair feedback within this workflow.",
            "pretraining_note":"Official cases are publicly available upstream; no claim of pretraining-unseen data.",
            "unit_note":"All cases are inputs for ONE programming problem, not independent programming tasks.",
        },
        "counts":dict(sorted(Counter(r["split"] for r in records).items())),
        "cases":records,
    }
    manifest_path=data_root/"manifest.json"
    existing=None
    if manifest_path.exists():
        existing=json.loads(manifest_path.read_text())
        comparable=dict(existing)
        comparable.pop("generated_utc",None)
        if comparable != manifest and not args.refresh:
            raise SystemExit("Frozen data manifest differs; inspect changes, then use --refresh deliberately.")
    manifest["generated_utc"]=(existing or {}).get(
        "generated_utc",datetime.now(timezone.utc).isoformat())
    for relative,content in files.items():
        path=ROOT/relative
        if path.exists() and path.read_bytes()!=content and not args.refresh:
            raise SystemExit(f"Frozen data file differs: {relative}; inspect before --refresh.")
    # Validation and drift checks completed; write only missing or explicitly refreshed bytes.
    for relative,content in files.items():
        path=ROOT/relative; path.parent.mkdir(exist_ok=True)
        if not path.exists() or path.read_bytes()!=content:
            path.write_bytes(content)
    rendered=(json.dumps(manifest,indent=2,sort_keys=True)+"\n").encode()
    if not manifest_path.exists() or manifest_path.read_bytes()!=rendered:
        manifest_path.write_bytes(rendered)
    print(json.dumps({
        "counts":manifest["counts"],"total_cases":len(records),
        "all_inputs_official_verifier":"PASS",
        "all_outputs_official_checker":"PASS",
        "dev_reference_vs_independent_exhaustive_oracle":"40/40 PASS",
        "manifest_sha256":sha(rendered),"source_commit":revision,
    },indent=2))

if __name__=="__main__":
    main()
