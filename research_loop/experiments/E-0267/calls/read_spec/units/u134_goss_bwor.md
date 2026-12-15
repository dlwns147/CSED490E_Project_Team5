# goss bwor bwor-BWOR-029 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_RIGHT
gold 4240.0 | CHEAP answer 530.0 | SPEC answer 4240.0 (status ok) | THINK right: True

## Problem
A hospital operates 24 hours a day. The number of nurses required during each 4-hour shift is:$2\!:\!00\!\sim\!6\!:\!00\!\longrightarrow\!10$ nurses, $6\!:\!00\!\sim$ 10:00\!\longrightarrow\!15$ nurses, $10:00\!\sim\!14:00\!\longrightarrow\!25$ nurses, $14:00\!\sim\!18\!:\!00\!\longrightarrow\!20$ nurses, $18\,;00\!\sim\!22\!:\!00\!\longrightarrow\!18$ nurses, $22\!:\!00\!\sim\!2\!:\!00\!-\!\!\!-\!12$ nurses. Nurses work in 6 shifts, each starting at: $2:00\,,6:00\,,10:00\,,14:00\,,18:00\,,22:00$ and each nurse works 8 consecutive hours. 

Now there’s a new scenario: The hospital can hire both full-time and temporary (contract) nurses. Both types work the same 8-hour shifts. Wages: Full-time nurse = ¥10/hour. Contract nurse = ¥15/hour. Task:Should the hospital hire contract nurses? If so, how many should be hired in each shift to minimize total labor cost, while still satisfying the required nurse coverage?

## CHEAP code
```python
from ortools.sat.python import cp_model

# Requirements for each 4‑hour shift
req = [10, 15, 25, 20, 18, 12]  # 2‑6, 6‑10, 10‑14, 14‑18, 18‑22, 22‑2

n = 6  # number of shifts

model = cp_model.CpModel()

# Decision variables: number of full‑time and contract nurses starting at each shift
full = [model.NewIntVar(0, 1000, f'full_{i}') for i in range(n)]
con =  [model.NewIntVar(0, 1000, f'con_{i}') for i in range(n)]

# Coverage constraints: each shift is covered by nurses starting at that shift
# and nurses starting at the previous shift (modulo 6)
for t in range(n):
    prev = (t - 1) % n
    model.Add(full[t] + con[t] + full[prev] + con[prev] >= req[t])

# Objective: minimize total cost (full = ¥10/h, contract = ¥15/h, 8 hours each)
cost = sum(10 * full[i] + 15 * con[i] for i in range(n))
model.Minimize(cost)

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 30.0

status = solver.Solve(model)

if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
    print(solver.ObjectiveValue())
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  - \(x_i\) – number of full‑time nurses hired for the shift that starts at hour \(2+4i\) ( \(i=0,\dots ,5\) ), integer, \(x_i\ge 0\).  
  - \(y_i\) – number of contract nurses hired for the same shift, integer, \(y_i\ge 0\).

- **Objective and direction**  
  Minimize total wage cost:  
  \[
  \min \; 8\sum_{i=0}^{5}\bigl(10\,x_i+15\,y_i\bigr)
  \]

- **Constraints**  
  For each 4‑hour shift \(j=0,\dots ,5\) (with required nurses \(r_j\)):
  \[
  \sum_{\substack{i=0\\ i=j\text{ or }i=j-1\ (\text{mod }6)}}^{5}\!(x_i+y_i)\;\ge\; r_j
  \]
  where the shift that starts at hour \(2+4i\) covers the shifts \(i\) and \((i+1)\bmod 6\).

  The required nurse numbers are  
  \(r=[10,15,25,20,18,12]\).

- **Reported value**  
  The optimal objective value (total wage cost in ¥).



## SPEC code
```python
from ortools.linear_solver import pywraplp

# required nurses per 4‑hour shift
r = [10, 15, 25, 20, 18, 12]
n = 6  # number of shift types

# create solver with SCIP backend
solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('No Best Solution')
    exit()

# decision variables: full‑time and contract nurses for each shift start
x = [solver.IntVar(0, solver.infinity(), f'x_{i}') for i in range(n)]
y = [solver.IntVar(0, solver.infinity(), f'y_{i}') for i in range(n)]

# constraints: each 4‑hour shift must have enough nurses
for j in range(n):
    # nurses covering shift j are those starting at j and at j-1 (mod n)
    idx1 = j
    idx2 = (j - 1) % n
    solver.Add(x[idx1] + y[idx1] + x[idx2] + y[idx2] >= r[j])

# objective: minimize total wage cost
obj = solver.Objective()
for i in range(n):
    obj.SetCoefficient(x[i], 8 * 10)   # full‑time wage
    obj.SetCoefficient(y[i], 8 * 15)   # contract wage
obj.SetMinimization()

status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(obj.Value()))
else:
    print('No Best Solution')

```

## SPEC stdout / error (tail)
4240


