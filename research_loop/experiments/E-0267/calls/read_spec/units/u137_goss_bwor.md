# goss bwor bwor-BWOR-074 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 2.5 | CHEAP answer 125000.0 | SPEC answer 968750000.0 (status ok) | THINK right: False

## Problem
large-scale exam has 50,000 participants, and based on their scores, the answer sheets are marked with A, B, C, D, or E, from highest to lowest. According to historical data from similar exams, the percentage distribution of these five grades is: A: 10%, B: 25%, C: 30%, D: 20%, E: 15%. If a computer is used to sort the answer sheets by recognizing one grade at a time (i.e., each scan can only detect one specific grade), Question: What order of sorting should be used to minimize the total sorting workload?

## CHEAP code
```python
#!/usr/bin/env python3
# Optimal order of grading to minimize total scanning workload

def main():
    # Probabilities for each grade
    probs = [0.10, 0.25, 0.30, 0.20, 0.15]  # A, B, C, D, E
    # Sort grades by decreasing probability (optimal order)
    sorted_probs = sorted(probs, reverse=True)
    # Compute weighted sum of positions
    weighted_sum = sum((i + 1) * p for i, p in enumerate(sorted_probs))
    # Total number of participants
    N = 50000
    # Total workload (number of scans)
    total_workload = weighted_sum * N
    print(int(total_workload))

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation**

*Variables and domains*  
`x[g]` – integer variable, the position (1‑5) of grade `g` in the scan order.  
Domain: `1 ≤ x[g] ≤ 5` and all `x[g]` are pairwise different (a permutation of the five grades).

*Objective and direction*  
Minimize the total workload  
\[
\sum_{g}\;\bigl(\text{remaining sheets before grade }g\bigr)\times\text{count}[g]
\]
where the remaining sheets before a grade are the sum of counts of all grades that are scheduled after it.  

*Constraints*  
1. `x[g]` are all different.  
2. For each grade `g`, the remaining sheets before it are  
   \[
   \sum_{h}\text{count}[h]\;\mathbf{1}_{x[h] > x[g]}
   \]
   (binary indicator that grade `h` is scheduled after `g`).  
3. The objective is the sum of these remaining sheets times the count of `g`.

*Reported value*  
The optimal minimal workload value (a non‑negative integer).

---



## SPEC code
```python
import itertools
from ortools.sat.python import cp_model

# Grade counts from the percentages
total = 50000
percent = {"A":10,"B":25,"C":30,"D":20,"E":15}
counts = {g: total*percent[g]//100 for g in percent}

grades = list(counts.keys())

# Build CP-SAT model
model = cp_model.CpModel()

# Position variables: 1..5
pos = {g:model.NewIntVar(1,5,f"pos_{g}") for g in grades}

# All different constraint
model.AddAllDifferent(pos.values())

# Auxiliary binary variables to indicate order
order = {}
for g in grades:
    for h in grades:
        if g==h: continue
        order[(g,h)] = model.NewBoolVar(f"{g}_after_{h}")

# Encode order: order[(g,h)] = 1 iff pos[g] > pos[h]
for g in grades:
    for h in grades:
        if g==h: continue
        # pos[g] - pos[h] >= 1  <=> order[(g,h)] = 1
        model.Add(pos[g] - pos[h] >= 1).OnlyEnforceIf(order[(g,h)])
        model.Add(pos[g] - pos[h] <= 0).OnlyEnforceIf(order[(g,h)].Not())

# Compute workload
workload = model.NewIntVar(0,10**9,"workload")
work_expr = []
for g in grades:
    # remaining sheets before g
    rem = []
    for h in grades:
        if g==h: continue
        rem.append(counts[h] * order[(h,g)])
    work_expr.append(sum(rem) * counts[g])

model.Add(workload == sum(work_expr))
model.Minimize(workload)

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 30.0
status = solver.Solve(model)

if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print(solver.ObjectiveValue())
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)
968750000.0


