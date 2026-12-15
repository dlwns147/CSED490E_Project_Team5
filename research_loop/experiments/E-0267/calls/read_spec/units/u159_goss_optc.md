# goss optc optc-99 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 104148.0 | CHEAP answer 118659.0 | SPEC answer 118659.0 (status ok) | THINK right: True

## Problem
You are managing a factory that produces three types of products: **product_0**, **product_1**, and **product_2**, over a five-period planning horizon. The factory operates with three types of machines: **grinders**, **drills**, and **borers**, each with specific capacities and maintenance schedules. Your goal is to maximize the factory's profit by optimizing production, inventory, and sales decisions while adhering to operational constraints.

The profit per unit sold is **$249** for **product_0**, **$222** for **product_1**, and **$249** for **product_2**. The holding cost for each unit in inventory is **$15** per period.

In the first period, the production of each product must equal the sum of its sales and inventory for that period. For subsequent periods, the inventory from the previous period plus the current production must equal the sum of current sales and inventory.

Each unit of **product_0** requires **2 hours** on grinders, **2 hours** on drills, and **1 hour** on borers. Each unit of **product_1** requires **1 hour** on grinders, **2 hours** on drills, and **1 hour** on borers. Each unit of **product_2** requires **1 hour** on grinders, **2 hours** on drills, and **2 hours** on borers.

The total available grinding capacity is **480 hours** per period, except in period 3, where it is **480 hours**. The total available drilling capacity is **320 hours** per period, except in period 1, where it is reduced to **160 hours**. The total available boring capacity is **160 hours** per period, except in period 0, where it is **0 hours**.

The maximum inventory capacity for each product is **80 units** per period. The maximum number of units that can be sold for each product in each period is as follows: **product_0**: **63** (period 0), **68** (period 1), **42** (period 2), **58** (period 3), **54** (period 4); **product_1**: **53** (period 0), **62** (period 1), **67** (period 2), **46** (period 3), **56** (period 4); **product_2**: **64** (period 0), **67** (period 1), **65** (period 2), **65** (period 3), **58** (period 4).

At the end of the planning horizon (period 4), the inventory for each product must be exactly **20 units**. All production, inventory, and sales quantities must be non-negative. Machine downtime for maintenance is accounted for in the capacity constraints.

Your task is to determine the optimal production, inventory, and sales plan that maximizes profit while satisfying all operational constraints.

## CHEAP code
```python
import sys
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Parameters
    periods = 5
    products = 3
    prod_names = ['product_0', 'product_1', 'product_2']
    profit = [249, 222, 249]
    holding_cost = 15

    # Machine hours per unit
    hours = {
        0: [2, 1, 1],  # grinders, drills, borers for product_0
        1: [2, 2, 1],
        2: [1, 2, 2],
    }

    # Machine capacities
    grinding_cap = [480]*5
    drilling_cap = [320]*5
    boring_cap  = [160]*5
    drilling_cap[0] = 160
    boring_cap[0]  = 0

    # Max sales per period
    max_sales = [
        [63, 53, 64],  # period 0
        [68, 62, 67],  # period 1
        [42, 67, 65],  # period 2
        [58, 46, 65],  # period 3
        [54, 56, 58],  # period 4
    ]

    # Inventory bounds
    max_inv = 80
    final_inv = 20

    # Decision variables
    prod = {}
    inv  = {}
    sell = {}
    for t in range(periods):
        for p in range(products):
            prod[(t,p)] = model.NewIntVar(0, 1000, f'prod_{t}_{p}')
            sell[(t,p)] = model.NewIntVar(0, max_sales[t][p], f'sell_{t}_{p}')
            inv[(t,p)]  = model.NewIntVar(0, max_inv, f'inv_{t}_{p}')

    # Inventory balance constraints
    for t in range(periods):
        for p in range(products):
            if t == 0:
                model.Add(prod[(t,p)] == sell[(t,p)] + inv[(t,p)])
            else:
                model.Add(inv[(t-1,p)] + prod[(t,p)] == sell[(t,p)] + inv[(t,p)])

    # Final inventory requirement
    for p in range(products):
        model.Add(inv[(periods-1,p)] == final_inv)

    # Machine capacity constraints
    for t in range(periods):
        # Grinding
        model.Add(
            sum(hours[p][0] * prod[(t,p)] for p in range(products)) <= grinding_cap[t]
        )
        # Drilling
        model.Add(
            sum(hours[p][1] * prod[(t,p)] for p in range(products)) <= drilling_cap[t]
        )
        # Boring
        model.Add(
            sum(hours[p][2] * prod[(t,p)] for p in range(products)) <= boring_cap[t]
        )

    # Objective: maximize profit - holding cost
    profit_expr = sum(
        profit[p] * sell[(t,p)] - holding_cost * inv[(t,p)]
        for t in range(periods) for p in range(products)
    )
    model.Maximize(profit_expr)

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

- **Variables**  
  \(p_{i,t}\) – production of product \(i\) in period \(t\) (integer, \(\ge0\)).  
  \(s_{i,t}\) – sales of product \(i\) in period \(t\) (integer, \(\ge0\)).  
  \(I_{i,t}\) – inventory of product \(i\) at the end of period \(t\) (integer, \(\ge0\)).  

- **Objective (maximize)**  
  \(\displaystyle \max \sum_{t=0}^{4}\sum_{i=0}^{2}\bigl( \text{rev}_{i}\,s_{i,t} - 15\,I_{i,t}\bigr)\)  
  where \(\text{rev}_{0}=249,\ \text{rev}_{1}=222,\ \text{rev}_{2}=249\).

- **Constraints**  
  1. **Production–sales–inventory balance**  
     - For \(t=0\): \(p_{i,0}=s_{i,0}+I_{i,0}\).  
     - For \(t>0\): \(I_{i,t-1}+p_{i,t}=s_{i,t}+I_{i,t}\).  
  2. **Machine capacity** (for each period \(t\))  
     - Grinders: \(2p_{0,t}+p_{1,t}+p_{2,t}\le G_t\) with \(G_t=480\) for all \(t\).  
     - Drills: \(2p_{0,t}+2p_{1,t}+2p_{2,t}\le D_t\) where \(D_0=160,\ D_t=320\) for \(t>0\).  
     - Borers: \(p_{0,t}+p_{1,t}+2p_{2,t}\le B_t\) where \(B_0=0,\ B_t=160\) for \(t>0\).  
  3. **Inventory capacity**  
     \(I_{i,t}\le 80\) for all \(i,t\).  
  4. **Sales limits** (given per product‑period table).  
  5. **Final inventory**  
     \(I_{i,4}=20\) for all \(i\).  
  6. **Non‑negativity** (already implicit in variable definition).

- **Reported value** – the optimal objective value (total profit).  

---------------------------------------------------------------------



## SPEC code
```python
import sys
from ortools.linear_solver import pywraplp

# Problem data
products = [0, 1, 2]
periods = range(5)

# Revenues per unit sold
rev = {0: 249, 1: 222, 2: 249}
holding_cost = 15

# Machine capacities per period
grinder_cap = {t: 480 for t in periods}
drill_cap   = {0: 160}
drill_cap.update({t: 320 for t in periods if t != 0})
borer_cap   = {0: 0}
borer_cap.update({t: 160 for t in periods if t != 0})

# Sales limits per product per period
sales_limit = {
    0: {0: 63, 1: 68, 2: 42, 3: 58, 4: 54},
    1: {0: 53, 1: 62, 2: 67, 3: 46, 4: 56},
    2: {0: 64, 1: 67, 2: 65, 3: 65, 4: 58}
}

# Production resource requirements per unit
req = {
    0: {'grinder': 2, 'drill': 2, 'borer': 1},
    1: {'grinder': 1, 'drill': 2, 'borer': 1},
    2: {'grinder': 1, 'drill': 2, 'borer': 2}
}

# Solver
solver = pywraplp.Solver.CreateSolver('SCIP')
if not solver:
    print('No Best Solution')
    sys.exit()

# Decision variables
p = {}  # production
s = {}  # sales
I = {}  # inventory
for i in products:
    for t in periods:
        p[i, t] = solver.IntVar(0, solver.infinity(), f'p_{i}_{t}')
        s[i, t] = solver.IntVar(0, solver.infinity(), f's_{i}_{t}')
        I[i, t] = solver.IntVar(0, solver.infinity(), f'I_{i}_{t}')

# Balance constraints
for i in products:
    # period 0
    solver.Add(p[i, 0] == s[i, 0] + I[i, 0])
    for t in periods[1:]:
        solver.Add(I[i, t-1] + p[i, t] == s[i, t] + I[i, t])

# Machine capacity constraints
for t in periods:
    # Grinder
    solver.Add(solver.Sum([req[i]['grinder'] * p[i, t] for i in products]) <= grinder_cap[t])
    # Drill
    solver.Add(solver.Sum([req[i]['drill'] * p[i, t] for i in products]) <= drill_cap[t])
    # Borer
    solver.Add(solver.Sum([req[i]['borer'] * p[i, t] for i in products]) <= borer_cap[t])

# Inventory capacity and sales limits
for i in products:
    for t in periods:
        solver.Add(I[i, t] <= 80)
        solver.Add(s[i, t] <= sales_limit[i][t])

# Final inventory requirement
for i in products:
    solver.Add(I[i, 4] == 20)

# Objective: maximize profit
objective = solver.Objective()
for t in periods:
    for i in products:
        objective.SetCoefficient(s[i, t], rev[i])
        objective.SetCoefficient(I[i, t], -holding_cost)
objective.SetMaximization()

status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(objective.Value()))
else:
    print('No Best Solution')

```

## SPEC stdout / error (tail)
118659


