import ortools, sys, os
print(ortools.__version__, os.cpu_count())
sys.path.insert(0,"."); import tir_native as T
P, prompt, grade = T.task("mcong"); PP={p["id"]:p for p in P}
print(len(P), [k for k in PP if k.startswith("bmo-shortlist-2019-c1")][:5])
