# HINT-PROBE descriptive read (not registered): fallback-on-no-answer vs hint, and each arm vs keeping the base answer; accuracy and utility. Run in poc/ on gs15. No temporary files.
import json, sys, collections
sys.path.insert(0, "/NAS/SJ/POSTECH/nlp/poc")
import tir_native as T, tir_score as S
for fam in ("euler", "or"):
    L = {a: {(z.get("set"), z["id"]): z for z in map(json.loads, open(f"{T.R}/agg/hintprobe_{fam}_{a}.jsonl")) if "correct" in z} for a in ("NONE", "BASE", "PERT")}
    ks = sorted(set(L["NONE"]) & set(L["BASE"]) & set(L["PERT"])); key = [f"{k[0]}:{k[1]}" for k in ks]
    emp = lambda z: z["pred"] is None or str(z["pred"]).strip() == ""
    # fallback: NONE answer, or the base answer when NONE ends with no answer (no hint shown; base tokens already paid in both arms)
    fb = [float(L["NONE"][k]["correct"] or (emp(L["NONE"][k]) and bool(L["BASE"][k]["base_correct"]))) for k in ks]
    b = [float(L["BASE"][k]["correct"]) for k in ks]; n = [float(L["NONE"][k]["correct"]) for k in ks]
    ne = sum(emp(L["NONE"][k]) for k in ks); ne_br = sum(emp(L["NONE"][k]) and L["BASE"][k]["base_correct"] for k in ks)
    print(f"{fam} n={len(ks)}: NONE empty {ne} (base right on {ne_br}); empty BASE {sum(emp(L['BASE'][k]) for k in ks)} PERT {sum(emp(L['PERT'][k]) for k in ks)}")
    print(f"  NONE {100*sum(n)/len(ks):.2f}  NONE+fallback-to-base {100*sum(fb)/len(ks):.2f}  BASE {100*sum(b)/len(ks):.2f}")
    print("  BASE − (NONE+fallback) acc", S.ci([100*(x-y) for x, y in zip(b, fb)], key))
    # where NONE gave an answer: does the hint still help?
    kk = [i for i, k in enumerate(ks) if not emp(L["NONE"][k])]
    print(f"  NONE answered (n={len(kk)}): NONE {100*sum(n[i] for i in kk)/len(kk):.2f}  BASE {100*sum(b[i] for i in kk)/len(kk):.2f}  BASE−NONE", S.ci([100*(b[i]-n[i]) for i in kk], [key[i] for i in kk]))
print("--- vs keeping the base answer (no re-solve, 0 extra tokens)")
for fam in ("euler", "or"):
    L = {a: {(z.get("set"), z["id"]): z for z in map(json.loads, open(f"{T.R}/agg/hintprobe_{fam}_{a}.jsonl")) if "correct" in z} for a in ("NONE", "BASE", "PERT")}
    ks = sorted(set(L["NONE"]) & set(L["BASE"]) & set(L["PERT"])); key = [f"{k[0]}:{k[1]}" for k in ks]
    keep = [float(bool(L["BASE"][k]["base_correct"])) for k in ks]
    for a in ("NONE", "BASE", "PERT"):
        acc = [float(L[a][k]["correct"]) for k in ks]; tk = [int(L[a][k]["tokens"] or 0) for k in ks]
        print(f"  {fam} {a} − KEEP: acc", S.ci([100*(x-y) for x, y in zip(acc, keep)], key), " U", S.ci([S.U(x, t) - S.U(y, 0) for x, y, t in zip(acc, keep, tk)], key))
    print(f"  {fam} KEEP acc {100*sum(keep)/len(ks):.2f}")
