"""OEIS-REF (PREREG_DIFF registration, 2026-12-01; an environment fix measured as such, not a method): our fresh-OEIS prompt shows a sequence's
name and comments only; 55 of 309 names cite another A-number whose definition the prompt does not give (12 / 30 sampled never-right sequences were
judged undetermined for this reason).  Arms, same harness as tir_oeisf (tir_native.solve, gpt-oss-120b medium, native tool), same seed for both:
  BASE  the stored prompt unchanged
  REF   the same prompt + one line per cited A-number: "Here Axxxxxx is: <its OEIS name>" (names only, fetched from oeis.org on 2026-12-01 into
        $POC_DATA/compute/oeis_fresh_refs.json; no terms of any sequence)
Population: the 55 fresh sequences whose name cites another A-number (all of them; frozen by the regex below).
Registered rule (fixed before running): REF - BASE >= +5 net sequences fully right AND paired accuracy lower bound > 0 -> the prompt omission is a
measured part of the fresh-OEIS failures and every later fresh-OEIS comparison uses REF; otherwise not shown.  Utility and tokens reported.
usage (gs15): python oeis_ref.py run <BASE|REF> | score      Rows: results/x44/agg/oeisref_<arm>_s4.jsonl
Temporary files: tir_native.solve closes its Tool (sbx_tir_* removed); nothing else is written."""
import json, os, re, sys, zlib, collections
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tir_native as T
R = T.R; SEED = 4; REFS = json.load(open(os.path.join(os.environ.get("POC_DATA", "/NAS/SJ/POSTECH/nlp_data"), "compute", "oeis_fresh_refs.json")))
cites = lambda p: [a for a in dict.fromkeys(re.findall(r"\bA\d{6}\b", p.get("name") or "")) if a != p["id"]]


def run(arm):
    P, prompt, grade = T.task("oeisf"); P = [p for p in P if cites(p)]; assert len(P) == 55, len(P)
    q = (lambda p: prompt(p) + "\n\n" + "\n".join(f"Here {a} is: {REFS[a]}" for a in cites(p))) if arm == "REF" else prompt
    path = f"{R}/agg/oeisref_{arm}_s{SEED}.jsonl"; done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()

    def one(p):
        try:
            z = T.solve(q(p), "medium", SEED * 1000 + zlib.crc32(p["id"].encode()) % 997)
        except Exception as e:
            z = {"final": "", "out_tokens": None, "calls": 0, "finish": "error " + repr(e)[:200], "codes": [], "outs": []}
        z.update(id=p["id"], arm=arm, **{k: v for k, v in grade(p, z["final"]).items() if k != "outs_"}); z["final"] = z["final"][-2000:]
        z["codes"] = [c[:3000] for c in z["codes"]]; z["outs"] = [o[:300] for o in z["outs"]]; return z
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 32))) as ex, open(path, "a") as f:
        for fu in as_completed([ex.submit(one, p) for p in P if p["id"] not in done]):
            f.write(json.dumps(fu.result()) + "\n"); f.flush()
    print("OEIS-REF", arm, "rows", sum(1 for _ in open(path)), flush=True)


def score():
    import tir_score as S
    L = {a: {z["id"]: z for z in map(json.loads, open(f"{R}/agg/oeisref_{a}_s{SEED}.jsonl"))} for a in ("BASE", "REF")}
    ks = sorted(set(L["BASE"]) & set(L["REF"])); unk = sum(L[a][k].get("out_tokens") is None for a in L for k in ks)
    print(f"OEIS-REF: {len(ks)} / 55 sequences with both arms; unknown-token sessions {unk}")
    for a in ("BASE", "REF"):
        r = [L[a][k] for k in ks]
        print(f"  {a}: {100*sum(bool(z['correct']) for z in r)/len(r):.1f}% fully right, mean right terms {sum(int(z.get('right') or 0) for z in r)/len(r):.1f}, tokens {sum(z['out_tokens'] or 0 for z in r)/len(r)/1000:.2f}k, U {sum(S.U(float(bool(z['correct'])), z['out_tokens'] or 0) for z in r)/len(r):.2f}")
    net = sum(bool(L["REF"][k]["correct"]) for k in ks) - sum(bool(L["BASE"][k]["correct"]) for k in ks)
    print("  REF − BASE: net", net, "; accuracy", S.ci([100 * (float(bool(L["REF"][k]["correct"])) - float(bool(L["BASE"][k]["correct"]))) for k in ks]),
          "; utility", S.ci([S.U(float(bool(L["REF"][k]["correct"])), L["REF"][k]["out_tokens"] or 0) - S.U(float(bool(L["BASE"][k]["correct"])), L["BASE"][k]["out_tokens"] or 0) for k in ks]))
    print("  flips:", [(k, "REF" if L["REF"][k]["correct"] else "BASE") for k in ks if bool(L["REF"][k]["correct"]) != bool(L["BASE"][k]["correct"])])
    print("  (registered rule: complete 55, no unknown tokens, net >= +5 and accuracy lower bound > 0)")


if __name__ == "__main__":
    run(sys.argv[2]) if sys.argv[1] == "run" else score()
