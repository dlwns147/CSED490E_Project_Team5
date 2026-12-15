# q4b mamo mamo_easy-596 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 84000 | CHEAP answer 84000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A transportation company needs to allocate its fleet of four types of vehicles: $x1$, $x2$, $x3$, and $x4$ for two major operations. The total number of vehicles available for each type are 700, 500, 600, and 800 respectively. Each type of vehicle has a different operating cost per day which is \$50, \$60, \$70, and \$80 respectively.\n\nFor the first operation, the company can only allocate a combined total of up to 1000 vehicles from types $x1$ and $x2$. For the second operation, they can allocate a combined total of up to 1200 vehicles from types $x3$ and $x4$. However, it is necessary that at least 800 vehicles come from types $x1$ or $x3$ to ensure enough heavy-duty capacity. Similarly, at least 600 vehicles must be either type $x2$ or type $x4$ for certain transportation requirements.\n\nThe company wants to minimize the total operating cost while meeting all these constraints considering that due to scheduling practicalities the number of allocated vehicles must be whole numbers. What would be this minimum daily operating cost in dollars rounded off to nearest dollar?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if not solver:
        print("No Best Solution")
        return

    # Decision variables: number of each vehicle type allocated
    x1 = solver.NumVar(0, 700, 'x1')
    x2 = solver.NumVar(0, 500, 'x2')
    x3 = solver.NumVar(0, 600, 'x3')
    x4 = solver.NumVar(0, 800, 'x4')

    # Objective: minimize total cost
    cost_x1 = 50
    cost_x2 = 60
    cost_x3 = 70
    cost_x4 = 80

    solver.Minimize(solver.Sum([cost_x1 * x1, cost_x2 * x2, cost_x3 * x3, cost_x4 * x4]))

    # Constraints
    # Constraint 1: x1 + x2 <= 1000
    solver.Add(x1 + x2 <= 1000)

    # Constraint 2: x3 + x4 <= 1200
    solver.Add(x3 + x4 <= 1200)

    # Constraint 3: x1 + x3 >= 800
    solver.Add(x1 + x3 >= 800)

    # Constraint 4: x2 + x4 >= 600
    solver.Add(x2 + x4 >= 600)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        total_cost = int(round(solver.Objective().Value()))
        print(total_cost)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
### Formulation

**Variables and domains:**

- $ x1 $: Number of type 1 vehicles allocated (integer, 0 ≤ $ x1 $ ≤ 700)
- $ x2 $: Number of type 2 vehicles allocated (integer, 0 ≤ $ x2 $ ≤ 500)
- $ x3 $: Number of type 3 vehicles allocated (integer, 0 ≤ $ x3 $ ≤ 600)
- $ x4 $: Number of type 4 vehicles allocated (integer, 0 ≤ $ x4 $ ≤ 800)

**Objective and direction:**

- Minimize total operating cost:  
  $ \text{Minimize } 50x1 + 60x2 + 70x3 + 80x4 $

**Constraints:**

- Operation 1: $ x1 + x2 \leq 1000 $
- Operation 2: $ x3 + x4 \leq 1200 $
- Heavy-duty capacity: $ x1 + x3 \geq 800 $
- Transportation requirements: $ x2 + x4 \geq 600 $
- Vehicle availability:  
  $ x1 \leq 700 $  
  $ x2 \leq 500 $  
  $ x3 \leq 600 $  
  $ x4 \leq 800 $

**Reported value:**

- Minimum daily operating cost in dollars, rounded to the nearest dollar.

---



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('scip')
    if not solver:
        print("No Best Solution")
        return

    # Create variables
    x1 = solver.NumVar(0, 700, 'x1')
    x2 = solver.NumVar(0, 500, 'x2')
    x3 = solver.NumVar(0, 600, 'x3')
    x4 = solver.NumVar(0, 800, 'x4')

    # Objective function: minimize cost
    objective = solver.Objective()
    objective.SetMinimization()
    objective.SetCoefficient(x1, 50)
    objective.SetCoefficient(x2, 60)
    objective.SetCoefficient(x3, 70)
    objective.SetCoefficient(x4, 80)
    objective.SetObjectiveValue(0)

    # Constraints
    # Operation 1: x1 + x2 <= 1000
    solver.Add(x1 + x2 <= 1000)

    # Operation 2: x3 + x4 <= 1200
    solver.Add(x3 + x4 <= 1200)

    # Heavy-duty capacity: x1 + x3 >= 800
    solver.Add(x1 + x3 >= 800)

    # Transportation requirements: x2 + x4 >= 600
    solver.Add(x2 + x4 >= 600)

    # Vehicle availability
    solver.Add(x1 <= 700)
    solver.Add(x2 <= 500)
    solver.Add(x3 <= 600)
    solver.Add(x4 <= 800)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        # Calculate and print the minimum cost
        total_cost = 50 * x1.solution_value() + 60 * x2.solution_value() + 70 * x3.solution_value() + 80 * x4.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_2g675hkf/main.py", line 55, in <module>
    main()
  File "/tmp/sbx_2g675hkf/main.py", line 23, in main
    objective.SetObjectiveValue(0)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveValue'

