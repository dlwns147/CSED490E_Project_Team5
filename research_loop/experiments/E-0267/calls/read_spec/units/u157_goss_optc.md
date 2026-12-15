# goss optc optc-6 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1078.0 | CHEAP answer 1078.0 | SPEC answer None (status re) | THINK right: True

## Problem
The problem involves scheduling the landings of six aircraft to minimize the total penalty costs associated with deviations from their target landing times. Each aircraft has a target landing time, an earliest possible landing time, and a latest possible landing time.

• Target landing times (minutes):
– aircraft_0: 244
– aircraft_1: 192
– aircraft_2: 293
– aircraft_3: 28
– aircraft_4: 150
– aircraft_5: 287

Penalties are incurred for landing early or late, with specific penalty rates for each aircraft: aircraft_0 has an early penalty rate of 72 and a late penalty rate of 59, aircraft_1 has an early penalty rate of 81 and a late penalty rate of 40, aircraft_2 has an early penalty rate of 46 and a late penalty rate of 34, aircraft_3 has an early penalty rate of 78 and a late penalty rate of 24, aircraft_4 has an early penalty rate of 40 and a late penalty rate of 80, and aircraft_5 has an early penalty rate of 60 and a late penalty rate of 14.

The landing times must respect minimum separation times between consecutive landings, which vary depending on the pair of aircraft. The required minimum separation times s_ij (in minutes, where i lands before j) are:

j → 0 1 2 3 4 5
i ↓
0 0 29 24 31 26 25
1 29 0 35 29 28 29
2 24 35 0 29 26 27
3 31 29 29 0 29 24
4 26 28 26 29 0 25
5 25 29 27 24 25 0

The separation constraints are enforced using binary decision variables that determine the order in which the aircraft land. The objective is to minimize the sum of early and late landing penalties, weighted by the respective penalty rates for each aircraft. The landing times must fall within the specified time windows for each aircraft: aircraft_0 must land between 221 and 281, aircraft_1 between 179 and 239, aircraft_2 between 268 and 300, aircraft_3 between 0 and 36, aircraft_4 between 131 and 191, and aircraft_5 between 265 and 300. The order of landings must ensure that the separation constraints are satisfied, with the specific separation times shown above for each pair of aircraft. The binary decision variables ensure that the separation constraints are met by determining the sequence of landings.

The problem requires determining the exact landing times for each aircraft within their respective time windows, ensuring that the separation requirements are met, and minimizing the total penalty costs. The binary variables are used to enforce the separation constraints, ensuring that if one aircraft lands before another, the required separation time is maintained. The constraints also ensure that the landing times fall within the specified time windows and that the penalties for early or late landings are correctly calculated based on the deviation from the target landing times. The binary variables are explicitly defined as binary (0 or 1) to determine the sequence of landings and enforce the separation constraints.

## CHEAP code
```python
# -*- coding: utf-8 -*-
"""
Optimal landing schedule for 6 aircraft.
Uses OR‑Tools CP‑SAT solver.
Prints only the optimal objective value or "No Best Solution" if infeasible.
"""

from ortools.sat.python import cp_model

def main():
    # Problem data
    target = [244, 192, 293, 28, 150, 287]
    early_rate = [72, 81, 46, 78, 40, 60]
    late_rate  = [59, 40, 34, 24, 80, 14]
    lower = [221, 179, 268,   0, 131, 265]
    upper = [281, 239, 300,  36, 191, 300]
    # Separation matrix s_ij (i before j)
    sep = [
        [0, 29, 24, 31, 26, 25],
        [29, 0, 35, 29, 28, 29],
        [24, 35, 0, 29, 26, 27],
        [31, 29, 29, 0, 29, 24],
        [26, 28, 26, 29, 0, 25],
        [25, 29, 27, 24, 25, 0]
    ]
    n = 6

    model = cp_model.CpModel()

    # Decision variables
    t = [model.NewIntVar(lower[i], upper[i], f"t{i}") for i in range(n)]
    e = [model.NewIntVar(0, upper[i]-lower[i], f"e{i}") for i in range(n)]
    l = [model.NewIntVar(0, upper[i]-lower[i], f"l{i}") for i in range(n)]

    # Early / late penalty variables
    for i in range(n):
        # e[i] >= target[i] - t[i]
        model.Add(e[i] >= target[i] - t[i])
        # l[i] >= t[i] - target[i]
        model.Add(l[i] >= t[i] - target[i])

    # Binary order variables
    x = {}
    BIG = 1000  # big M
    for i in range(n):
        for j in range(i+1, n):
            x[i, j] = model.NewBoolVar(f"x_{i}_{j}")   # i before j
            x[j, i] = model.NewBoolVar(f"x_{j}_{i}")   # j before i
            # exactly one of them is true
            model.Add(x[i, j] + x[j, i] == 1)

            # separation constraints
            model.Add(t[j] >= t[i] + sep[i][j] - BIG * (1 - x[i, j]))
            model.Add(t[i] >= t[j] + sep[j][i] - BIG * (1 - x[j, i]))

    # Objective
    obj = sum(early_rate[i] * e[i] + late_rate[i] * l[i] for i in range(n))
    model.Minimize(obj)

    # Solve
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  - \(t_i\in\{0,\dots,300\}\) landing time of aircraft \(i\) (integer minutes).  
  - \(e_i\in\{0,\dots,300\}\) early penalty amount for aircraft \(i\).  
  - \(l_i\in\{0,\dots,300\}\) late penalty amount for aircraft \(i\).  
  - \(x_{ij}\in\{0,1\}\) binary, \(x_{ij}=1\) iff aircraft \(i\) lands before \(j\).  
  - \(f_i\in\{0,1\}\) early‑flag, \(g_i\in\{0,1\}\) late‑flag, with \(f_i+g_i=1\).

- **Objective (minimize)**  
  \(\displaystyle \min \sum_i (\text{earlyRate}_i\,e_i + \text{lateRate}_i\,l_i)\).

- **Constraints**  
  1. **Time windows**  
     \(\text{start}_i \le t_i \le \text{end}_i\).  
  2. **Early/late selection**  
     \(f_i+g_i=1\).  
  3. **Early penalty linearization**  
     \(e_i \ge \text{target}_i - t_i\),  
     \(e_i \le \text{target}_i - t_i + M\,f_i\),  
     \(e_i \le M(1-f_i)\).  
  4. **Late penalty linearization**  
     \(l_i \ge t_i - \text{target}_i\),  
     \(l_i \le t_i - \text{target}_i + M\,g_i\),  
     \(l_i \le M(1-g_i)\).  
  5. **Separation order** (for every unordered pair \(i<j\))  
     \(x_{ij}+x_{ji}=1\).  
     \(t_j - t_i + M(1-x_{ij}) \ge s_{ij}\).  
     \(t_i - t_j + M(1-x_{ji}) \ge s_{ij}\).

- **Reported value**  
  Optimal objective value (sum of weighted penalties).  

---  



## SPEC code
```python
# Python 3 program using OR-Tools CP-SAT

from ortools.sat.python import cp_model

def main():
    # Data
    targets = [244, 192, 293, 28, 150, 287]
    early_rates = [72, 81, 46, 78, 40, 60]
    late_rates  = [59, 40, 34, 24, 80, 14]
    starts = [221, 179, 268,   0, 131, 265]
    ends   = [281, 239, 300,  36, 191, 300]
    s = [
        [0, 29, 24, 31, 26, 25],
        [29, 0, 35, 29, 28, 29],
        [24, 35, 0, 29, 26, 27],
        [31, 29, 29, 0, 29, 24],
        [26, 28, 26, 29, 0, 25],
        [25, 29, 27, 24, 25, 0]
    ]
    n = len(targets)
    M = 1000  # big-M

    model = cp_model.CpModel()

    # Variables
    t = [model.NewIntVar(0, 300, f"t{i}") for i in range(n)]
    e = [model.NewIntVar(0, 300, f"e{i}") for i in range(n)]
    l = [model.NewIntVar(0, 300, f"l{i}") for i in range(n)]
    f_flag = [model.NewBoolVar(f"f{i}") for i in range(n)]
    g_flag = [model.NewBoolVar(f"g{i}") for i in range(n)]
    x = {}
    for i in range(n):
        for j in range(i+1, n):
            x[(i,j)] = model.NewBoolVar(f"x{i}_{j}")

    # Time window constraints
    for i in range(n):
        model.Add(t[i] >= starts[i])
        model.Add(t[i] <= ends[i])

    # Early/late flag
    for i in range(n):
        model.Add(f_flag[i] + g_flag[i] == 1)

    # Early penalty linearization
    for i in range(n):
        model.Add(e[i] >= targets[i] - t[i])
        model.Add(e[i] <= targets[i] - t[i] + M * f_flag[i])
        model.Add(e[i] <= M * (1 - f_flag[i]))

    # Late penalty linearization
    for i in range(n):
        model.Add(l[i] >= t[i] - targets[i])
        model.Add(l[i] <= t[i] - targets[i] + M * g_flag[i])
        model.Add(l[i] <= M * (1 - g_flag[i]))

    # Separation constraints
    for i in range(n):
        for j in range(i+1, n):
            # Order binary
            model.Add(x[(i,j)] + x[(j,i)] == 1)
            # Separation if i before j
            model.Add(t[j] - t[i] + M * (1 - x[(i,j)]) >= s[i][j])
            # Separation if j before i
            model.Add(t[i] - t[j] + M * (1 - x[(j,i)]) >= s[j][i])

    # Objective
    obj_terms = []
    for i in range(n):
        obj_terms.append(early_rates[i] * e[i])
        obj_terms.append(late_rates[i] * l[i])
    model.Minimize(sum(obj_terms))

    # Solve
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(solver.ObjectiveValue())
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_ioxq1ku5/main.py", line 85, in <module>
    main()
  File "/tmp/sbx_ioxq1ku5/main.py", line 61, in main
    model.Add(x[(i,j)] + x[(j,i)] == 1)
                         ~^^^^^^^
KeyError: (1, 0)

