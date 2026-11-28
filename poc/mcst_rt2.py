"""MCST-RT, parser fix (PREREG_DIFF amendment 2026-11-28 20:35 UTC): mcst_rt.py read the verdict with \\boxed{CONSISTENT}; the model writes
\\boxed{\\text{CONSISTENT}}, so 315 of 329 seed-3 verdicts were read as missing and refine ran on 4 attempts only (mcst_OPTV_s3/4: superseded).
  reflag <seed>  re-read every stored CMP text -> results/x44/mcst_rt2_s<seed>.jsonl (same rows, corrected flag)
  refine <seed>  Opt-Verifier refinement on the corrected flags -> results/x44/mcst_OPTV2_s<seed>.jsonl
usage: TIR_ENV=1 POC_BASE_URL=... python mcst_rt2.py reflag|refine <seed>
Temporary files: refine's sandboxes are removed by Tool.close() inside mcst_run.solve_own."""
import json, os, re, sys, zlib
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mcst_run as M
import mcst_rt as RTM
R = M.R
PAT = re.compile(r"\\boxed\{\s*(?:\\text\{|\\textbf\{|\\mathrm\{)?\s*\**\s*(CONSISTENT|INCONSISTENT)")


def verdict(t):
    m = PAT.findall(t or "")
    if m:
        return m[-1] == "INCONSISTENT"
    w = re.findall(r"\b(INCONSISTENT|CONSISTENT)\b", t or "")
    return (w[-1] == "INCONSISTENT") if w else None


def reflag(seed):
    Z = [json.loads(l) for l in open(f"{R}/mcst_rt_s{seed}.jsonl")]
    with open(f"{R}/mcst_rt2_s{seed}.jsonl", "w") as f:
        for z in Z:
            if z.get("why") != "no code":
                z["flag"] = verdict(z.get("cmp"))
            f.write(json.dumps(z) + "\n")
    print(f"MCST-RT2 reflag s{seed}: flagged {sum(z['flag'] is True for z in Z)} of {len(Z)}, no verdict {sum(z['flag'] is None for z in Z)}", flush=True)


def refine(seed):
    A = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s{seed}.jsonl"))}; P = {p["name"]: p for p in M.problems()}
    RT = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_rt2_s{seed}.jsonl"))}
    out = f"{R}/mcst_OPTV2_s{seed}.jsonl"; done = {json.loads(l)["id"] for l in open(out)} if os.path.exists(out) else set()

    def one(k):
        c = RT[k]["cmp"].split("\\boxed")[0][-2500:]
        try:
            z = M.solve_own(P[k]["prompt"] + RTM.FB.format(c=c, a=(A[k]["final"] or "(none)")[-1500:]), "medium", 7000 + seed * 1000 + zlib.crc32(k.encode()) % 997)
        except Exception as e:
            z = {"final": "", "out_tokens": 0, "calls": 0, "finish": "error " + repr(e)[:200]}
        z["id"] = k; z["final"] = (z.get("final") or "")[-6000:]; z.pop("codes", None); z["outs"] = [o[:300] for o in z.get("outs", [])]
        return z
    todo = [k for k in sorted(RT) if RT[k]["flag"] is True and k in P and k not in done]
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 48))) as ex, open(out, "a") as f:
        for fu in as_completed([ex.submit(one, k) for k in todo]):
            f.write(json.dumps(fu.result()) + "\n"); f.flush()
    print(f"MCST-RT2 refine s{seed}: {sum(1 for _ in open(out))} rows", flush=True)


if __name__ == "__main__":
    {"reflag": reflag, "refine": refine}[sys.argv[1]](int(sys.argv[2]))
