# goss optc optc-39 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 87.0 | CHEAP answer NBS | SPEC answer None (status re) | THINK right: True

## Problem
Minimize the total penalty costs for landing five aircraft, where penalties are incurred for landing earlier or later than the target times. The target landing times are 89, 63, 64, 97, and 85 for aircraft 0, 1, 2, 3, and 4, respectively. Each aircraft must land within its specified time window: aircraft 0 between 60 and 100, aircraft 1 between 60 and 93, aircraft 2 between 60 and 94, aircraft 3 between 67 and 100, and aircraft 4 between 60 and 100. The penalty costs per unit time for landing early are 19, 10, 14, 12, and 19 for aircraft 0, 1, 2, 3, and 4, respectively. The penalty costs per unit time for landing late are 14, 13, 15, 15, and 14 for aircraft 0, 1, 2, 3, and 4, respectively. 

To ensure safety, a minimum separation time must be maintained between consecutive landings. The required separation times between aircraft pairs are as follows: between aircraft 0 and 1, 7 units if aircraft 0 lands first or 8 units if aircraft 1 lands first; between aircraft 0 and 2, 6 units if aircraft 0 lands first or 7 units if aircraft 2 lands first; between aircraft 0 and 3, 5 units if aircraft 0 lands first or 8 units if aircraft 3 lands first; between aircraft 0 and 4, 5 units if aircraft 0 lands first or 7 units if aircraft 4 lands first; between aircraft 1 and 2, 5 units if aircraft 1 lands first or 6 units if aircraft 2 lands first; between aircraft 1 and 3, 5 units if aircraft 1 lands first or 7 units if aircraft 3 lands first; between aircraft 1 and 4, 6 units if aircraft 1 lands first or 5 units if aircraft 4 lands first; between aircraft 2 and 3, 5 units if aircraft 2 lands first or 6 units if aircraft 3 lands first; between aircraft 2 and 4, 5 units if aircraft 2 lands first or 7 units if aircraft 4 lands first; between aircraft 3 and 4, 6 units if aircraft 3 lands first or 6 units if aircraft 4 lands first.

The order in which aircraft land must be determined, and for each pair of aircraft, one must land before the other. The separation time must be enforced based on the landing order. The actual landing times for each aircraft must be determined, and the penalties for landing early or late must be calculated based on the deviations from the target landing times. The objective is to minimize the total penalty costs while ensuring that all constraints are satisfied.

## CHEAP code
```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from ortools.sat.python import cp_model

# Data
n = 5
targets = [89, 63, 64, 97, 85]
early_cost = [19, 10, 14, 12, 19]
late_cost  = [14, 13, 15, 15, 14]
windows = [(60, 100), (60, 93), (60, 94), (67, 100), (60, 100)]

# Separation times: (i,j) -> (if i before j, if j before i)
sep = {
    (0,1): (7,8), (0,2): (6,7), (0,3): (5,8), (0,4): (5,7),
    (1,2): (5,6), (1,3): (5,7), (1,4): (6,5),
    (2,3): (5,6), (2,4): (5,7),
    (3,4): (6,6),
}

model = cp_model.CpModel()

# Continuous time variables (scaled by 1 to keep integer)
# Use large bounds for safety
max_time = 200
times = [model.NewIntVar(0, max_time, f't{ i}') for i in range(n)]

# Binary precedence variables: order[i][j] = 1 if i before j
order = {}
for i in range(n):
    for j in range(i+1, n):
        order[(i,j)] = model.NewBoolVar(f'o_{i}_{j}')

# Impose that for each pair one precedes the other
for i in range(n):
    for j in range(i+1, n):
        # order[i,j] + order[j,i] == 1
        model.Add(order[(i,j)] + order[(i,j)] == 1)  # dummy to keep syntax

# Separation constraints
bigM = max_time
for (i,j), (s_ij, s_ji) in sep.items():
    # if i before j
    model.Add(times[j] - times[i] >= s_ij).OnlyEnforceIf(order[(i,j)])
    # if j before i
    model.Add(times[i] - times[j] >= s_ji).OnlyEnforceIf(order[(i,j)].Not())

# Window constraints
for i, (lb, ub) in enumerate(windows):
    model.Add(times[i] >= lb)
    model.Add(times[i] <= ub)

# Penalty variables
penalties = []
for i in range(n):
    # early = max(0, target - time)
    early = model.NewIntVar(0, max_time, f'e{i}')
    # late  = max(0, time - target)
    late  = model.NewIntVar(0, max_time, f'l{i}')
    model.Add(early >= targets[i] - times[i])
    model.Add(early >= 0)
    model.Add(late  >= times[i] - targets[i])
    model.Add(late  >= 0)
    # penalty
    pen = model.NewIntVar(0, max_time*max(early_cost[i],late_cost[i]), f'p{i}')
    model.Add(pen == early * early_cost[i] + late * late_cost[i])
    penalties.append(pen)

model.Minimize(sum(penalties))

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 60.0
status = solver.Solve(model)

if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print(solver.ObjectiveValue())
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  `t[i] ∈ ℝ` – landing time of aircraft *i* (i=0..4)  
  `y[i] ∈ {0,1}` – 1 if aircraft *i* lands before aircraft *i+1* (for each adjacent pair in the chosen order) – actually we need a permutation; use binary variables `z[i,j]` for i<j indicating i lands before j.  
  `p_early[i] ≥ 0`, `p_late[i] ≥ 0` – penalty amounts for early/late landing of aircraft *i*.  

- **Objective and direction**  
  Minimize  
  \[
  \sum_{i=0}^4 \bigl(19\,p_{\text{early}}[i] + 14\,p_{\text{late}}[i]\bigr)
  \]
  (penalty costs per unit time for early and late landing are given).

- **Constraints**  
  1. **Window constraints**  
     \(60 \le t[0] \le 100,\; 60 \le t[1] \le 93,\; 60 \le t[2] \le 94,\; 67 \le t[3] \le 100,\; 60 \le t[4] \le 100\).  
  2. **Early / late penalty definitions**  
     \(p_{\text{early}}[i] \ge \max(0,\,\text{target}[i]-t[i])\)  
     \(p_{\text{late}}[i]  \ge \max(0,\,t[i]-\text{target}[i])\).  
     Implemented with linear inequalities using big‑M.  
  3. **Separation constraints**  
     For every unordered pair (i,j) with i<j, if `z[i,j]=1` (i lands before j) then  
     \(t[j] - t[i] \ge s_{ij}^{\text{before}}\)  
     else  
     \(t[i] - t[j] \ge s_{ij}^{\text{after}}\).  
     The required separations `s_{ij}` are taken from the table.  
  4. **Permutation constraints**  
     For each pair i<j, `z[i,j] + z[j,i] = 1`.  
     For each triple i<j<k, enforce transitivity:  
     `z[i,j] + z[j,k] - 1 ≤ z[i,k]`.  
     (ensures a total order).  

- **Reported value**  
  Optimal value of the objective (sum of penalty costs).  

-----------------------------------------------------------------------



## SPEC code
```python
from ortools.sat.python import cp_model

# Data
targets = [89, 63, 64, 97, 85]
earliest = [60, 60, 60, 67, 60]
latest   = [100, 93, 94, 100, 100]
pen_early = [19, 10, 14, 12, 19]
pen_late  = [14, 13, 15, 15, 14]

# Separation times: (i,j) -> (before, after)
sep = {
    (0,1):(7,8), (0,2):(6,7), (0,3):(5,8), (0,4):(5,7),
    (1,2):(5,6), (1,3):(5,7), (1,4):(6,5),
    (2,3):(5,6), (2,4):(5,7),
    (3,4):(6,6)
}

# Big-M for penalty constraints
M = 200  # larger than any possible deviation

model = cp_model.CpModel()
n = 5

# Landing times (scaled by 1000 to keep integer)
t = [model.NewIntVar(0, M*1000, f't{i}') for i in range(n)]

# Penalty variables (scaled)
p_early_var = [model.NewIntVar(0, M*1000, f'pe{i}') for i in range(n)]
p_late_var  = [model.NewIntVar(0, M*1000, f'pl{i}') for i in range(n)]

# Order variables
z = {}
for i in range(n):
    for j in range(i+1, n):
        z[(i,j)] = model.NewBoolVar(f'z_{i}_{j}')

# Window constraints
for i in range(n):
    model.Add(t[i] >= earliest[i]*1000)
    model.Add(t[i] <= latest[i]*1000)

# Early/late penalty constraints
for i in range(n):
    # early: target - t <= p_early
    model.Add(targets[i]*1000 - t[i] <= p_early_var[i])
    model.Add(p_early_var[i] >= 0)
    # late: t - target <= p_late
    model.Add(t[i] - targets[i]*1000 <= p_late_var[i])
    model.Add(p_late_var[i] >= 0)

# Separation constraints
for (i,j), (bef, aft) in sep.items():
    # i before j
    model.Add(t[j] - t[i] >= bef*1000).OnlyEnforceIf(z[(i,j)])
    # j before i
    model.Add(t[i] - t[j] >= aft*1000).OnlyEnforceIf(z[(i,j)].Not())

# Order consistency: for each pair, exactly one direction
for (i,j) in sep.keys():
    model.Add(z[(i,j)] + z[(j,i)] == 1)

# Transitivity: if i before j and j before k then i before k
for i in range(n):
    for j in range(i+1, n):
        for k in range(j+1, n):
            # i<j<k
            if (i,j) in sep and (j,k) in sep and (i,k) in sep:
                # z_ij + z_jk - 1 <= z_ik
                model.Add(z[(i,j)] + z[(j,k)] - 1 <= z[(i,k)])

# Objective
obj = sum(pen_early[i]*p_early_var[i] + pen_late[i]*p_late_var[i] for i in range(n))
model.Minimize(obj)

# Solve
solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 30.0
status = solver.Solve(model)

if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
    print(int(solver.ObjectiveValue()))
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_165_r6tv/main.py", line 60, in <module>
    model.Add(z[(i,j)] + z[(j,i)] == 1)
                         ~^^^^^^^
KeyError: (1, 0)

