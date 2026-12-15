# q8b mamo mamo_easy-490 seed 1 — CHEAP_SILENT_WRONG_THINK_RIGHT_SPEC_WRONG
gold 1670000 | CHEAP answer NBS | SPEC answer None (status re) | THINK right: True

## Problem
A military commander needs to allocate resources between two types of units, $X$ and $Y$, where the allocations must be whole numbers due to the nature of the units. The total number of units that can be supported is constrained by available resources: 10 units of X and 20 units of Y together cannot exceed 3000 due to logistical constraints. To achieve a strategic objective, the combined strength of 3 units of X and 5 units of Y must be at least 500. Furthermore, there should not be a difference in allocation exceeding 1000 between unit X and unit Y for maintaining balance in force deployment.\n\nEach unit of $X$ requires $\$10,000$ worth support points whereas each unit of $Y$ requires $\$20,000$. The commander aims to minimize the total support points allocated while adhering to these constraints. Calculate the minimum total cost required for this operation in dollars, rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables
    x = solver.IntVar(0, 10, 'x')  # Units of X (max 10)
    y = solver.IntVar(0, 20, 'y')  # Units of Y (max 20)

    # Objective: minimize total cost
    # Cost: 10000*x + 20000*y
    objective = solver.Objective()
    objective.SetCoefficient(x, 10000)
    objective.SetCoefficient(y, 20000)
    objective.SetMinimization()

    # Constraints

    # 1. 10x + 20y <= 3000
    constraint1 = solver.Constraint(-solver.infinity(), 3000, 'constraint1')
    constraint1.SetCoefficient(x, 10)
    constraint1.SetCoefficient(y, 20)

    # 2. 3x + 5y >= 500
    constraint2 = solver.Constraint(500, solver.infinity(), 'constraint2')
    constraint2.SetCoefficient(x, 3)
    constraint2.SetCoefficient(y, 5)

    # 3. |x - y| <= 1000
    # This is equivalent to x - y <= 1000 and y - x <= 1000
    constraint3 = solver.Constraint(-solver.infinity(), 1000, 'constraint3')
    constraint3.SetCoefficient(x, 1)
    constraint3.SetCoefficient(y, -1)

    constraint4 = solver.Constraint(-solver.infinity(), 1000, 'constraint4')
    constraint4.SetCoefficient(y, 1)
    constraint4.SetCoefficient(x, -1)

    # Solve the problem
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"Optimal cost: ${int(objective.Value())}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**  
  - $ x $: number of units of type $ X $, integer, $ x \geq 0 $  
  - $ y $: number of units of type $ Y $, integer, $ y \geq 0 $

- **Objective and direction:**  
  - Minimize total support cost: $ 10000x + 20000y $

- **Constraints:**  
  - $ 10x + 20y \leq 3000 $ (logistical constraint)  
  - $ 3x + 5y \geq 500 $ (strategic objective)  
  - $ |x - y| \leq 1000 $ (balance in force deployment)

- **Reported value:**  
  - Minimum total cost in dollars



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    x = solver.IntVar(0, solver.infinity(), 'x')
    y = solver.IntVar(0, solver.infinity(), 'y')

    # Objective: minimize total cost
    cost = 10000 * x + 20000 * y
    solver.Minimize(cost)

    # Constraints
    # 10x + 20y <= 3000
    solver.Add(10 * x + 20 * y <= 3000)

    # 3x + 5y >= 500
    solver.Add(3 * x + 5 * y >= 500)

    # |x - y| <= 1000 => -1000 <= x - y <= 1000
    solver.Add(x - y <= 1000)
    solver.Add(y - x <= 1000)

    # Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"Minimum total cost: ${int(cost.Value())}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

ent call last):
  File "/tmp/sbx_wusnh60h/main.py", line 35, in <module>
    main()
  File "/tmp/sbx_wusnh60h/main.py", line 30, in main
    print(f"Minimum total cost: ${int(cost.Value())}")
                                      ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

