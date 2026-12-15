# q4b mamo mamo_easy-515 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 5000 | CHEAP answer 5000.0 | SPEC answer 20000.0 (status ok) | THINK right: False

## Problem
A transportation company is planning to allocate its fleet of vehicles across three routes: $X, Y$, and $Z$. Each route requires a different type of vehicle with varying operating costs. The operating cost per vehicle for routes $X, Y$, and $Z$ are 10, 15, and 20 units respectively. The company aims to minimize the total operating cost while adhering to the following constraints:\n\n- Due to traffic restrictions and road capacity, the combined number of vehicles on routes X and Y cannot exceed 1000.\n- Similarly, the combined number of vehicles on routes Y and Z cannot exceed 800 due to similar limitations.\n- To maintain service levels across all regions served by these routes, the sum of vehicles on routes X and Z must be at least 500.\n\nThe allocation must also respect individual route capacity limits due to physical or regulatory restrictions: route X can accommodate up to 700 vehicles; route Y can have a maximum of 600 vehicles; while route Z can only handle up to 400 vehicles. Given that each route's allocation must be in whole numbers due to the indivisible nature of a vehicle,\n\nWhat is the minimum total operating cost for this scenario when optimal allocations are made for each route? Please provide your answer rounded to nearest whole number.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Variables: number of vehicles on routes X, Y, Z
    x = solver.NumVar(0, 700, 'X')
    y = solver.NumVar(0, 600, 'Y')
    z = solver.NumVar(0, 400, 'Z')

    # Objective: minimize total operating cost
    cost_x = 10
    cost_y = 15
    cost_z = 20
    objective = cost_x * x + cost_y * y + cost_z * z
    solver.Minimize(objective)

    # Constraints
    # 1. X + Y <= 1000
    solver.Add(x + y <= 1000)

    # 2. Y + Z <= 800
    solver.Add(y + z <= 800)

    # 3. X + Z >= 500
    solver.Add(x + z >= 500)

    # 4. X <= 700
    solver.Add(x <= 700)

    # 5. Y <= 600
    solver.Add(y <= 600)

    # 6. Z <= 400
    solver.Add(z <= 400)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = int(round(solver.Objective().Value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
### Formulation

**Variables and domains:**

- $ x $: Number of vehicles on route X (integer, $ 0 \leq x \leq 700 $)
- $ y $: Number of vehicles on route Y (integer, $ 0 \leq y \leq 600 $)
- $ z $: Number of vehicles on route Z (integer, $ 0 \leq z \leq 400 $)

**Objective and direction:**

- Minimize total operating cost: $ 10x + 15y + 20z $
- Direction: Minimize

**Constraints:**

- $ x + y \leq 1000 $ (X and Y combined cannot exceed 1000)
- $ y + z \leq 800 $ (Y and Z combined cannot exceed 800)
- $ x + z \geq 500 $ (X and Z combined must be at least 500)
- $ x \leq 700 $ (X capacity limit)
- $ y \leq 600 $ (Y capacity limit)
- $ z \leq 400 $ (Z capacity limit)

**Reported value:**

- Minimum total operating cost (in units)

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Define variables
    x = solver.NumVar(0, 700, 'x')
    y = solver.NumVar(0, 600, 'y')
    z = solver.NumVar(0, 400, 'z')

    # Objective: minimize 10x + 15y + 20z
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 10)
    objective.SetCoefficient(y, 15)
    objective.SetCoefficient(z, 20)
    objective.SetMaximization()  # This line is redundant, but needed for SCIP

    # Constraints
    # x + y <= 1000
    solver.Add(x + y <= 1000)
    # y + z <= 800
    solver.Add(y + z <= 800)
    # x + z >= 500
    solver.Add(x + z >= 500)
    # x <= 700 (already defined in variable domain)
    # y <= 600 (already defined in variable domain)
    # z <= 400 (already defined in variable domain)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = 10 * x.solution_value() + 15 * y.solution_value() + 20 * z.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
20000


