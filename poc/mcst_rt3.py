"""MCST-RT3 (PREREG_DIFF amendment 2026-11-28 20:37 UTC): the round-trip check with the comparison restricted to the mathematical problem.
mcst_rt.py's CMP prompt asked the critic to check "the answer form" too; on correct seed-3 attempts every one of the 186 INCONSISTENT verdicts
cites output form (returns None instead of "UNSATISFIABLE", prints extra values) — irrelevant under the submit interface and not what Opt-Verifier
compares (the model's structure). BT unchanged except that it no longer asks for the answer form; CMP compares variables, domains, constraints,
indexing and fixed values only and is told to ignore how results are printed or returned. Fresh calls (stored descriptions are truncated).
  check <seed>   -> results/x44/mcst_rt3_s<seed>.jsonl ;  refine <seed> -> results/x44/mcst_OPTV3_s<seed>.jsonl (flagged attempts only)
usage: TIR_ENV=1 POC_BASE_URL=... python mcst_rt3.py check|refine <seed>
Temporary files: refine's sandboxes are removed by Tool.close() inside mcst_run.solve_own; check runs no code."""
import json, os, re, sys, zlib
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mcst_run as M
import mcst_rt as RTM
import mcst_rt2 as RT2
R = M.R
BT = ("Below is a Python program written to solve one combinatorial constraint-satisfaction problem. You are NOT shown the problem. From the code alone, "
      "state precisely the mathematical problem it solves: the variables and their domains, every constraint (with the exact indexing conventions: 0- or "
      "1-based, which positions or pairs each constraint ranges over) and every fixed value. Ignore how the program prints or returns its result.\n\n```python\n{code}\n```")
CMP = ("Problem statement:\n{p}\n\nDescription of the mathematical problem that a program actually solves (written by someone who saw only the program):\n{d}\n\n"
       "Does the program solve the same mathematical problem? Compare only the variables, domains, constraints, indexing conventions and fixed values. "
       "Ignore how results are printed, returned or formatted, and how an unsatisfiable case is reported. List each mathematical discrepancy (or 'none'), "
       "then answer \\boxed{{CONSISTENT}} or \\boxed{{INCONSISTENT}}.")


def check(seed):
    import llm
    A = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s{seed}.jsonl"))}; P = {p["name"]: p for p in M.problems()}
    out = f"{R}/mcst_rt3_s{seed}.jsonl"; done = {json.loads(l)["id"] for l in open(out)} if os.path.exists(out) else set()

    def one(k):
        z = A[k]; h = zlib.crc32(k.encode()) % 997; code = RTM.code_of(z)
        if not code:
            return {"id": k, "flag": None, "tok": 0, "why": "no code"}
        b = llm.chat(BT.format(code=code), think=True, max_tokens=12000, temperature=1.0, effort="medium", seed=51000 + seed * 1000 + h)
        c = llm.chat(CMP.format(p=P[k]["prompt"], d=(b.get("text") or "")[-6000:]), think=True, max_tokens=12000, temperature=1.0, effort="medium", seed=53000 + seed * 1000 + h)
        t = c.get("text") or ""
        return {"id": k, "flag": RT2.verdict(t), "tok": (b.get("out_tokens") or 0) + (c.get("out_tokens") or 0), "desc": (b.get("text") or "")[-3000:], "cmp": t[-3000:]}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 48))) as ex, open(out, "a") as f:
        for fu in as_completed([ex.submit(one, k) for k in sorted(A) if k in P and k not in done]):
            f.write(json.dumps(fu.result()) + "\n"); f.flush()
    Z = [json.loads(l) for l in open(out)]
    print(f"MCST-RT3 check s{seed}: {len(Z)} rows; flagged {sum(z['flag'] is True for z in Z)}, no verdict {sum(z['flag'] is None for z in Z)}; tokens {sum(z['tok'] for z in Z)/len(Z)/1000:.2f}k", flush=True)


def refine(seed):
    A = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s{seed}.jsonl"))}; P = {p["name"]: p for p in M.problems()}
    RT = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_rt3_s{seed}.jsonl"))}
    out = f"{R}/mcst_OPTV3_s{seed}.jsonl"; done = {json.loads(l)["id"] for l in open(out)} if os.path.exists(out) else set()

    def one(k):
        c = RT[k]["cmp"].split("\\boxed")[0][-2500:]
        try:
            z = M.solve_own(P[k]["prompt"] + RTM.FB.format(c=c, a=(A[k]["final"] or "(none)")[-1500:]), "medium", 9000 + seed * 1000 + zlib.crc32(k.encode()) % 997)
        except Exception as e:
            z = {"final": "", "out_tokens": 0, "calls": 0, "finish": "error " + repr(e)[:200]}
        z["id"] = k; z["final"] = (z.get("final") or "")[-6000:]; z.pop("codes", None); z["outs"] = [o[:300] for o in z.get("outs", [])]
        return z
    todo = [k for k in sorted(RT) if RT[k]["flag"] is True and k in P and k not in done]
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 48))) as ex, open(out, "a") as f:
        for fu in as_completed([ex.submit(one, k) for k in todo]):
            f.write(json.dumps(fu.result()) + "\n"); f.flush()
    print(f"MCST-RT3 refine s{seed}: {sum(1 for _ in open(out))} rows", flush=True)


if __name__ == "__main__":
    {"check": check, "refine": refine}[sys.argv[1]](int(sys.argv[2]))
