"""ORPOOL3 scorer (PREREG_DIFF, 2026-11-30): a fresh OR pool — S0 seeds 5 / 6 with the values-only aggregator (seed 57) on their disagreements,
and seed 7 as the independent third vote. (1) RECIPE − ONE utility, by set; (2) AGGV − MAJ3 accuracy on the disagreements, by problem.
usage: python orpool3_score.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tir_score as S, tir_native as T, vsimpl_or as V
U = S.U; Z = [json.loads(l) for l in open(f"{T.R}/agg/recipe3_or_s57_p56.jsonl")]
d = [U(float(z["correct"]), sum(z["att_tokens"]) + z["agg_tokens"]) - sum(U(float(c), t) for c, t in zip(z["cand_correct"], z["att_tokens"])) / 2 for z in Z]
acc = [100 * (float(z["correct"]) - sum(z["cand_correct"]) / 2) for z in Z]; key = [z["set"] for z in Z]
dis = [z for z in Z if z["how"] != "agree"]
print(f"ORPOOL3: {len(Z)} problems, disagreements {len(dis)}; RECIPE − ONE utility {S.ci(d, key)}; accuracy {S.ci(acc, key)}")
third = {}; dm = []
for z in dis:
    st = z["set"]
    if st not in third:
        os.environ["NLOPT_SET"] = st; P, prompt, grade = T.task(st)
        third[st] = ({x["id"]: x for x in map(json.loads, open(f"{T.R}/tirsub3_S0_{st}_medium_s7.jsonl"))}, {p["id"]: p for p in P}, grade)
    R7, PP, grade = third[st]; r = R7.get(z["id"])
    if r is None:
        continue
    g = grade(PP[z["id"]], r.get("final") or ""); t = {"one_pred": g["pred"]}; a, b = {"one_pred": z["cand"][0]}, {"one_pred": z["cand"][1]}
    win = z["cand_correct"][1] if (V.same(t, b) and not V.same(t, a)) else z["cand_correct"][0]
    dm.append(100 * (float(z["correct"]) - float(win)))
print(f"  AGGV − MAJ3 (third vote seed 7) on {len(dm)} disagreements: {S.ci(dm)}")
