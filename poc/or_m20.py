"""ORM20 (PREREG_DIFF, 2026-11-30): the OR values-only recipe with gpt-oss-20b. Same code (tir_submit.py S0 attempts, recipe3.run_or aggregator);
only the results folder differs: results/x44/oss20/ (so no 120B row is touched).
usage: TIR_ENV=1 POC_BASE_URL=... python or_m20.py attempt <set> <seed> | agg   |   python or_m20.py score
Temporary files: sandboxes removed by Tool.close() inside tir_submit.solve."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ["CONTENT"] = "values"     # or_agg reads it at import: the values-only arm
import tir_native as T
T.R = os.path.join(T.R, "oss20"); os.makedirs(T.R, exist_ok=True)
import tir_submit as TS          # R = T.R at import -> oss20
_call = T.Tool.call


def _guarded(self, code, t):
    """amendment 2026-12-01 01:2x (as MCST-AGG20): a sandbox line that is not JSON is treated like a crashed session (restart, model told)"""
    try:
        return _call(self, code, t)
    except ValueError:
        self.kill(); return "The session produced unreadable output and was restarted; variables are lost."


T.Tool.call = _guarded
import or_agg as O               # OUT = T.R/agg at import -> oss20/agg
import recipe3
SETS = "optibench bwor easyc indc logior mamoc nl4c omtf optc optmath optnew".split()

if __name__ == "__main__":
    if sys.argv[1] == "attempt":
        TS.main("S0", sys.argv[2], "medium", int(sys.argv[3]))
    elif sys.argv[1] == "agg":
        os.environ.update(R3POOL="1,2", R3SEED="61"); recipe3.run_or()
    else:
        import tir_score as S, vsimpl_or as V
        U = S.U; Z = [json.loads(l) for l in open(f"{O.OUT}/recipe3_or_s61.jsonl")]
        d = [U(float(z["correct"]), sum(z["att_tokens"]) + z["agg_tokens"]) - sum(U(float(c), t) for c, t in zip(z["cand_correct"], z["att_tokens"])) / 2 for z in Z]
        acc = [100 * (float(z["correct"]) - sum(z["cand_correct"]) / 2) for z in Z]; key = [z["set"] for z in Z]; dis = [z for z in Z if z["how"] != "agree"]
        print(f"ORM20: {len(Z)} problems, disagreements {len(dis)}; ONE {100*sum(sum(z['cand_correct'])/2 for z in Z)/len(Z):.2f}% RECIPE {100*sum(z['correct'] for z in Z)/len(Z):.2f}%")
        print("  DECISIVE RECIPE − ONE utility (by set):", S.ci(d, key), "; accuracy", S.ci(acc, key), "; aggregator median tokens", sorted(z["agg_tokens"] for z in dis)[len(dis) // 2] if dis else 0)
        third = {}; dm = []
        for z in dis:
            st = z["set"]
            if st not in third:
                os.environ["NLOPT_SET"] = st; P, prompt, grade = T.task(st)
                third[st] = ({x["id"]: x for x in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s3.jsonl"))}, {p["id"]: p for p in P}, grade)
            R3, PP, grade = third[st]; r = R3.get(z["id"])
            if r is None:
                continue
            g = grade(PP[z["id"]], r.get("final") or ""); t = {"one_pred": g["pred"]}; a, b = {"one_pred": z["cand"][0]}, {"one_pred": z["cand"][1]}
            win = z["cand_correct"][1] if (V.same(t, b) and not V.same(t, a)) else z["cand_correct"][0]
            dm.append(100 * (float(z["correct"]) - float(win)))
        print(f"  AGGV − MAJ3 (third 20B attempt, seed 3) on {len(dm)} disagreements:", S.ci(dm))
