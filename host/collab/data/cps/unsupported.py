# Families whose objects are real / rational / unbounded with no finite domain implied by the statement.
import json
U = {
 "emc-2023-2": "Points in the real plane; statement implies no integrality or coordinate bound, so a grid would be an invented discretisation. Unsupported.",
 "imo-shortlist-2017-n6": "Positive rationals with numerators/denominators of up to n digits (>=10^23); unbounded rationals, not a finite domain and beyond int64 products. Unsupported.",
 "swiss-2019-3": "Periodic sequences of positive reals satisfying a rational recurrence; real-valued, no finite domain implied. Unsupported.",
 "swiss-2024-3": "a,b,c,d positive reals with polynomial (in)equalities; real-valued, no integrality or bounds implied. Unsupported.",
 "tot-2018-1": "Positive irreducible fractions (rationals) with no bound on numerator/denominator; a bound would be invented. Unsupported.",
 "usamts-1998-1-4": "Seven points in the real plane with exact Euclidean distances; no integrality implied. Unsupported.",
}
ids = [x["id"] for x in json.load(open("/home1/leesangjun/SJ/POSTECH/nlp/host/collab/data/hard11_instances.json"))]
with open("unsupported.jsonl", "w") as f:
    for i in ids:
        fam = i.split("__")[0]
        if fam in U:
            f.write(json.dumps(dict(id=i, family=fam, status="unsupported", solve_seconds=None, checker="not run", note=U[fam])) + "\n")
