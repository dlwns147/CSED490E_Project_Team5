"""MCST-RT (PREREG_DIFF, 2026-11-28): a round-trip consistency check of a stored OWN-EF attempt on MathConstraint, (a) as Opt-Verifier's
structure-side verification (2605.29556, ICML 2026: back-translate the generated model to the problem it encodes, compare with the statement,
binary consistency + comment; their refinement step then rewrites the model from the comment) and (b) as a candidate GATE for our judge (the
failures left on MathConstraint are convention misreadings that first-attempt length does not see: pooled AUROC 0.44).
  check <seed>   two plain chat calls per attempt (no tool): BT sees ONLY the attempt's code cells and states the CSP it encodes; CMP sees the
                 statement and that description and answers CONSISTENT / INCONSISTENT with the discrepancies -> results/x44/mcst_rt_s<seed>.jsonl
  refine <seed>  Opt-Verifier's refinement, adapted: a fresh OWN-EF attempt (same native tool and interface) on every attempt CMP flagged,
                 given the reviewer's discrepancies and the previous answer -> results/x44/mcst_OPTV_s<seed>.jsonl (graded by mcst_grade.py)
usage: TIR_ENV=1 POC_BASE_URL=... python mcst_rt.py check|refine <seed>
Temporary files: refine's sandboxes are removed by Tool.close() inside mcst_run.solve_own; check runs no code."""
import json, os, re, sys, zlib
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mcst_run as M
R = M.R
BT = ("Below is a Python program written to solve one combinatorial constraint-satisfaction problem. You are NOT shown the problem. From the code alone, "
      "state precisely the problem it solves: the variables and their domains, every constraint (with the exact indexing conventions: 0- or 1-based, "
      "which positions or pairs each constraint ranges over), every fixed value, and what the program reports as the answer and in what form.\n\n```python\n{code}\n```")
CMP = ("Problem statement:\n{p}\n\nDescription of the problem that a program actually solves (written by someone who saw only the program):\n{d}\n\n"
       "Does the program solve exactly the stated problem? Check every variable, domain, constraint, indexing convention, fixed value and the answer form. "
       "List each discrepancy (or 'none'), then answer \\boxed{{CONSISTENT}} or \\boxed{{INCONSISTENT}}.")
FB = ("\n\nA reviewer compared a previous program for this problem with the statement and reported these discrepancies:\n{c}\nThe previous answer was: {a}\n"
      "The review may be wrong. Solve the problem again from the statement.")


def code_of(z):
    cs = [c for c in (z.get("codes") or []) if c.strip()]
    return "\n\n# ---- next cell ----\n\n".join(cs)[-9000:]


def check(seed):
    import llm
    A = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s{seed}.jsonl"))}; P = {p["name"]: p for p in M.problems()}
    out = f"{R}/mcst_rt_s{seed}.jsonl"; done = {json.loads(l)["id"] for l in open(out)} if os.path.exists(out) else set()

    def one(k):
        z = A[k]; h = zlib.crc32(k.encode()) % 997; code = code_of(z)
        if not code:
            return {"id": k, "flag": None, "tok": 0, "why": "no code"}
        b = llm.chat(BT.format(code=code), think=True, max_tokens=12000, temperature=1.0, effort="medium", seed=41000 + seed * 1000 + h)
        c = llm.chat(CMP.format(p=P[k]["prompt"], d=(b.get("text") or "")[-6000:]), think=True, max_tokens=12000, temperature=1.0, effort="medium", seed=43000 + seed * 1000 + h)
        t = c.get("text") or ""; m = re.findall(r"\\boxed\{\s*(CONSISTENT|INCONSISTENT)\s*\}", t)
        return {"id": k, "flag": (m[-1] == "INCONSISTENT") if m else None, "tok": (b.get("out_tokens") or 0) + (c.get("out_tokens") or 0),
                "desc": (b.get("text") or "")[-3000:], "cmp": t[-3000:]}
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 48))) as ex, open(out, "a") as f:
        for fu in as_completed([ex.submit(one, k) for k in sorted(A) if k in P and k not in done]):
            f.write(json.dumps(fu.result()) + "\n"); f.flush()
    Z = [json.loads(l) for l in open(out)]
    print(f"MCST-RT check s{seed}: {len(Z)} rows; flagged {sum(z['flag'] is True for z in Z)}, no verdict {sum(z['flag'] is None for z in Z)}; tokens {sum(z['tok'] for z in Z)/len(Z)/1000:.2f}k", flush=True)


def refine(seed):
    A = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_OWNEF_s{seed}.jsonl"))}; P = {p["name"]: p for p in M.problems()}
    RT = {z["id"]: z for z in map(json.loads, open(f"{R}/mcst_rt_s{seed}.jsonl"))}
    out = f"{R}/mcst_OPTV_s{seed}.jsonl"; done = {json.loads(l)["id"] for l in open(out)} if os.path.exists(out) else set()

    def one(k):
        c = RT[k]["cmp"]; c = c.split("\\boxed")[0][-2500:]
        try:
            z = M.solve_own(P[k]["prompt"] + FB.format(c=c, a=(A[k]["final"] or "(none)")[-1500:]), "medium", 7000 + seed * 1000 + zlib.crc32(k.encode()) % 997)
        except Exception as e:
            z = {"final": "", "out_tokens": 0, "calls": 0, "finish": "error " + repr(e)[:200]}
        z["id"] = k; z["final"] = (z.get("final") or "")[-6000:]; z.pop("codes", None); z["outs"] = [o[:300] for o in z.get("outs", [])]
        return z
    todo = [k for k in sorted(RT) if RT[k]["flag"] is True and k in P and k not in done]
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 48))) as ex, open(out, "a") as f:
        for fu in as_completed([ex.submit(one, k) for k in todo]):
            f.write(json.dumps(fu.result()) + "\n"); f.flush()
    print(f"MCST-RT refine s{seed}: {sum(1 for _ in open(out))} rows", flush=True)


if __name__ == "__main__":
    {"check": check, "refine": refine}[sys.argv[1]](int(sys.argv[2]))
