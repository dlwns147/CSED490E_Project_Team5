# q8b mamo mamo_easy-423 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 80000 | CHEAP answer 80000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A manufacturing company produces two types of products: Steel and Aluminum. The production capacity allows them to produce up to 5000 units in total, but due to market demands, the company must manufacture at least 1000 units of Steel and 2000 units of Aluminum. The cost per unit for producing Steel is $20, and for Aluminum it is $30. The objective is to minimize the total production cost while satisfying these constraints, with the number of units produced being whole numbers due to practical reasons.\n\nGiven these conditions, what would be the minimum total cost (in dollars) for this manufacturing scenario? Provide your answer rounded to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define variables
    steel = solver.IntVar(1000, 5000, 'steel')
    aluminum = solver.IntVar(2000, 5000, 'aluminum')

    # Constraint: total production <= 5000
    solver.Add(steel + aluminum <= 5000)

    # Objective: minimize cost = 20*steel + 30*aluminum
    cost = 20 * steel + 30 * aluminum
    solver.Minimize(cost)

    # Solve the problem
    status = solver.Solve()

    # Check if a solution was found
    if status == pywraplp.Solver.OPTIMAL:
        total_cost = cost.solution_value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**  
  - $ x $: number of Steel units (integer, $ x \geq 1000 $, $ x \leq 5000 $)  
  - $ y $: number of Aluminum units (integer, $ y \geq 2000 $, $ y \leq 5000 $)  

- **Objective and direction:**  
  - Minimize total cost: $ 20x + 30y $  

- **Constraints:**  
  - $ x + y \leq 5000 $ (total production capacity)  
  - $ x \geq 1000 $ (minimum Steel units)  
  - $ y \geq 2000 $ (minimum Aluminum units)  
  - $ x, y \in \mathbb{Z}^+ $ (whole numbers)  

- **Reported value:**  
  - Minimum total cost in dollars  



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    x = solver.IntVar(1000, 5000, 'x')  # Steel units
    y = solver.IntVar(2000, 5000, 'y')  # Aluminum units

    # Objective: minimize cost = 20x + 30y
    cost = 20 * x + 30 * y
    solver.Minimize(cost)

    # Constraints
    solver.Add(x + y <= 5000)  # Total production capacity constraint

    # Solve the problem
    status = solver.Solve()

    # Check for optimal solution
    if status == pywraplp.Solver.OPTIMAL:
        print(f"Minimum total cost: ${int(cost.Value())}")
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

ent call last):
  File "/tmp/sbx_q5scu327/main.py", line 28, in <module>
    main()
  File "/tmp/sbx_q5scu327/main.py", line 23, in main
    print(f"Minimum total cost: ${int(cost.Value())}")
                                      ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

