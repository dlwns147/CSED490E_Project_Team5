"""MCST-CERT2 (PREREG_DIFF amendment, 2026-11-29): CERT with the return message lacking its last sentence ("If you submit UNSATISFIABLE again it
will be accepted."). In CERT, 54 of 66 returned 120B claims (seed 7) were resubmitted at the very next call, which the sentence invites.
Everything else is mcst_cert.py unchanged (a repeated UNSATISFIABLE still stands, unannounced). Output: results/x44/[oss20/]mcst_CERT2_s<seed>.jsonl
usage: TIR_ENV=1 POC_BASE_URL=... [MCST_SUB=oss20] python mcst_cert2.py <seed>
Temporary files: the sandbox directory (with subs.jsonl and the ledger) is removed by tool.close() in mcst_cert.solve_cert."""
import json, os, sys, zlib
from concurrent.futures import ThreadPoolExecutor, as_completed
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mcst_cert as C
M = C.M
OLD = " If you submit UNSATISFIABLE again it will be accepted."
assert C.REJECT.endswith(OLD); C.REJECT = C.REJECT[: -len(OLD)]


def run(seed):
    path = f"{M.R}/mcst_CERT2_s{seed}.jsonl"; done = {json.loads(l)["id"] for l in open(path)} if os.path.exists(path) else set()

    def one(p):
        try:
            z = C.solve_cert(p["prompt"], "medium", seed * 1000 + zlib.crc32(p["name"].encode()) % 997)
        except Exception as e:
            z = {"final": "", "one_final": "", "out_tokens": 0, "one_tokens": 0, "calls": 0, "finish": "error " + repr(e)[:200]}
        z["id"] = p["name"]; z["final"] = (z.get("final") or "")[-6000:]; z["one_final"] = (z.get("one_final") or "")[-6000:]
        z["codes"] = [c[:3000] for c in z.get("codes", [])]; z["outs"] = [o[:300] for o in z.get("outs", [])]
        return z
    with ThreadPoolExecutor(int(os.environ.get("TIR_WORKERS", 48))) as ex, open(path, "a") as f:
        for fu in as_completed([ex.submit(one, p) for p in M.problems()[:int(os.environ.get("MCST_N", 0)) or None] if p["name"] not in done]):
            z = fu.result()
            if str(z.get("finish", "")).startswith("error"):      # not written: a rerun of the same seed retries it
                print("ERROR row", z["id"], z["finish"][:200], flush=True); continue
            f.write(json.dumps(z) + "\n"); f.flush()
    Z = [json.loads(l) for l in open(path)]
    print(f"MCST CERT2 s{seed}: {len(Z)} rows; returned {sum(z.get('cert_n', 0) > 0 for z in Z)}; changed {sum(z['final'] != z['one_final'] for z in Z)}", flush=True)


if __name__ == "__main__":
    run(int(sys.argv[1]))
