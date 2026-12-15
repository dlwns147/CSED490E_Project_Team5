# goss bwor bwor-BWOR-021 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 155.0 | CHEAP answer 155.0 | SPEC answer None (status re) | THINK right: True

## Problem
A company has 4 thousand yuan in capital and can invest in three projects: A, B, and C. The benefit values corresponding to different investment amounts for each project are shown in Table 7-18. How should the funds be allocated to maximize the total benefit(in thousand yuan)? Formulate and solve the mathematical model.

\begin{table}[h]
    \centering
    \caption{Benefit values for different investment amounts (Table 7-18)}
    \renewcommand{\arraystretch}{1.2}
    \begin{tabular}{c|ccccc}
        \toprule
        Project & \multicolumn{5}{c}{Investment Amount (thousand yuan)} \\
        \cmidrule(lr){2-6}
        & 0 & 1 & 2 & 3 & 4 \\
        \midrule
        A & 0 & 41 & 48 & 60 & 66 \\
        B & 0 & 42 & 50 & 60 & 66 \\
        C & 0 & 64 & 68 & 78 & 76 \\
        \bottomrule
    \end{tabular}
\end{table}

## CHEAP code
```python
# -*- coding: utf-8 -*-
"""
Optimal allocation of 4 thousand yuan among projects A, B, C
to maximize total benefit.
"""

from ortools.sat.python import cp_model

# Benefit table (rows: A, B, C; columns: investment 0-4)
benefit = [
    [0, 41, 48, 60, 66],   # A
    [0, 42, 50, 60, 66],   # B
    [0, 64, 68, 78, 76]    # C
]

# Create model
model = cp_model.CpModel()

# Decision variables: investment amounts (0‑4)
x = {}
for i, proj in enumerate(['A', 'B', 'C']):
    x[i] = model.NewIntVar(0, 4, f'x_{proj}')

# Total investment constraint (4 thousand yuan)
model.Add(sum(x[i] for i in range(3)) == 4)

# Objective: maximize total benefit
obj_expr = sum(benefit[i][x[i].Value()] if hasattr(x[i], 'Value') else 0 for i in range(3))
# Since we cannot use .Value() here, we build expression via element constraints
obj = []
for i in range(3):
    # Element constraint: benefit[i][x[i]] == value
    val = model.NewIntVar(0, max(benefit[i]), f'val_{i}')
    model.AddElement(x[i], benefit[i], val)
    obj.append(val)
model.Maximize(sum(obj))

# Solve
solver = cp_model.CpSolver()
status = solver.Solve(model)

# Output result
if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print(solver.ObjectiveValue())
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**:  
  \(x_A, x_B, x_C \in \{0,1,2,3,4\}\) (amount of thousand yuan invested in projects A, B, C)

- **Objective and direction**:  
  Maximize \(Z = 41x_A + 48x_A^2? \)  
  (Use the table values:  
  \(Z = 0x_A + 41x_A(1) + 48x_A(2) + 60x_A(3) + 66x_A(4) +\)  
  \(+ 0x_B + 42x_B(1) + 50x_B(2) + 60x_B(3) + 66x_B(4) +\)  
  \(+ 0x_C + 64x_C(1) + 68x_C(2) + 78x_C(3) + 76x_C(4)\))  

- **Constraints**:  
  \(x_A + x_B + x_C \le 4\) (total available capital)

- **Reported value**:  
  Optimal value of \(Z\) (in thousand yuan)

---



## SPEC code
```python
# -*- coding: utf-8 -*-
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Variables: investment in each project (0–4 thousand yuan)
    xA = model.NewIntVar(0, 4, 'xA')
    xB = model.NewIntVar(0, 4, 'xB')
    xC = model.NewIntVar(0, 4, 'xC')

    # Benefit values for each possible investment (index = amount)
    benefit_A = [0, 41, 48, 60, 66]
    benefit_B = [0, 42, 50, 60, 66]
    benefit_C = [0, 64, 68, 78, 76]

    # Objective: maximize total benefit
    obj = (
        benefit_A[xA] + benefit_B[xB] + benefit_C[xC]
    )
    model.Maximize(obj)

    # Total capital constraint
    model.Add(xA + xB + xC <= 4)

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

 call last):
  File "/tmp/sbx_f36h_xzl/main.py", line 36, in <module>
    main()
  File "/tmp/sbx_f36h_xzl/main.py", line 19, in main
    benefit_A[xA] + benefit_B[xB] + benefit_C[xC]
    ~~~~~~~~~^^^^
TypeError: list indices must be integers or slices, not ortools.sat.python.cp_model_helper.IntVar

