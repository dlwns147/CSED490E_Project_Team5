# q4b mamo mamo_easy-349 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 4500 | CHEAP answer 4500.0 | SPEC answer None (status re) | THINK right: False

## Problem
In a healthcare scenario, a hospital administrator is planning the allocation of resources between four departments: $X$ (General Medicine), $Y$ (Surgery), $Z$ (Pediatrics) and $W$ (Geriatrics). The total number of resources for each department are constrained due to budget limitations and patient needs. Each resource in the departments has different costs associated with it, quantified as $\$30$, $\$20$, $\$40$, and $\$50$, respectively. \n\nThe hospital has the following constraints on their resource allocation:- The combined resources of General Medicine (department $X$) and Surgery(department $Y$) must be at least 100 units to ensure adequate service levels.- Pediatrics(department $Z$) and Geriatrics(department $W$) can't have more than 200 units combined due to limited specialist staff availability.\n- Additionally, General Medicine(department X) together with Pediatrics(department Z) must have at least 150 units considering the high demand for these services.- Lastly, there should not be more than a difference of 50 units between Surgery (department Y) and Geriatrics (department W).\n\nGiven these conditions and aiming for whole numbers of resources due to practicality reasons, what is the minimum total cost for the hospital given the optimal allocation of resources among the four departments? Provide your answer rounded to nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Decision variables: x, y, z, w (number of resources in each department)
    x = solver.NumVar(0, solver.infinity(), "x")
    y = solver.NumVar(0, solver.infinity(), "y")
    z = solver.NumVar(0, solver.infinity(), "z")
    w = solver.NumVar(0, solver.infinity(), "w")

    # Objective function: minimize total cost
    # Costs: X = $30, Y = $20, Z = $40, W = $50
    objective = 30 * x + 20 * y + 40 * z + 50 * w
    solver.Minimize(objective)

    # Constraints

    # 1. X + Y >= 100
    solver.Add(x + y >= 100)

    # 2. Z + W <= 200
    solver.Add(z + w <= 200)

    # 3. X + Z >= 150
    solver.Add(x + z >= 150)

    # 4. |Y - W| <= 50
    solver.Add(y - w <= 50)
    solver.Add(w - y <= 50)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = 30 * x.solution_value() + 20 * y.solution_value() + 40 * z.solution_value() + 50 * w.solution_value()
        print(round(total_cost))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
### Compact Formulation

**Variables and domains:**

- $ x $: Number of resources allocated to General Medicine (X), integer ≥ 0  
- $ y $: Number of resources allocated to Surgery (Y), integer ≥ 0  
- $ z $: Number of resources allocated to Pediatrics (Z), integer ≥ 0  
- $ w $: Number of resources allocated to Geriatrics (W), integer ≥ 0  

**Objective and direction:**

- Minimize total cost:  
  $ \text{Minimize } 30x + 20y + 40z + 50w $  

**Constraints:**

- $ x + y \geq 100 $: General Medicine and Surgery must have at least 100 units  
- $ z + w \leq 200 $: Pediatrics and Geriatrics combined cannot exceed 200 units  
- $ x + z \geq 150 $: General Medicine and Pediatrics must have at least 150 units  
- $ |y - w| \leq 50 $: Difference between Surgery and Geriatrics cannot exceed 50 units  
- All variables are integers ≥ 0  

**Reported value:**

- Minimum total cost (in dollars), rounded to nearest dollar.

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

    # Create variables
    x = solver.NumVar(0, solver.infinity(), 'x')
    y = solver.NumVar(0, solver.infinity(), 'y')
    z = solver.NumVar(0, solver.infinity(), 'z')
    w = solver.NumVar(0, solver.infinity(), 'w')

    # Objective: minimize cost
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x, 30)
    objective.SetCoefficient(y, 20)
    objective.SetCoefficient(z, 40)
    objective.SetCoefficient(w, 50)
    objective.SetObjectiveCoefficient(x, 30)
    objective.SetObjectiveCoefficient(y, 20)
    objective.SetObjectiveCoefficient(z, 40)
    objective.SetObjectiveCoefficient(w, 50)

    # Constraints
    # 1. x + y >= 100
    solver.Add(x + y >= 100)

    # 2. z + w <= 200
    solver.Add(z + w <= 200)

    # 3. x + z >= 150
    solver.Add(x + z >= 150)

    # 4. |y - w| <= 50
    solver.Add(y - w <= 50)
    solver.Add(w - y <= 50)

    # Solve
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = int(round(30 * x.solution_value() + 20 * y.solution_value() + 40 * z.solution_value() + 50 * w.solution_value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

ecent call last):
  File "/tmp/sbx_7i4k3qpm/main.py", line 52, in <module>
    main()
  File "/tmp/sbx_7i4k3qpm/main.py", line 23, in main
    objective.SetObjectiveCoefficient(x, 30)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveCoefficient'

