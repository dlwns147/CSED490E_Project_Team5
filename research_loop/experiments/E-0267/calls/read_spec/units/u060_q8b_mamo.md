# q8b mamo mamo_easy-193 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 2050 | CHEAP answer 2050.0 | SPEC answer None (status re) | THINK right: True

## Problem
A transportation company is planning to allocate its fleet of vehicles across three different routes: X, Y, and Z. The total number of vehicles available for these routes cannot exceed 1000 due to resource limitations. To meet the minimum demand, route X requires at least 300 vehicles, route Y requires at least 200 vehicles, and route Z requires at least 150 vehicles. Each vehicle allocated to routes X, Y, and Z incurs costs of $3, $2, and $5 respectively. The company aims to minimize the total cost while adhering to these constraints and ensuring that all allocations are in whole numbers due to the indivisible nature of the resources being allocated. What is the minimum total cost required for this allocation plan? Please give your answer in dollars rounded to the nearest whole dollar.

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
    x = solver.IntVar(0, 1000, 'x')  # Vehicles for route X
    y = solver.IntVar(0, 1000, 'y')  # Vehicles for route Y
    z = solver.IntVar(0, 1000, 'z')  # Vehicles for route Z

    # Objective function: minimize cost
    cost = 3 * x + 2 * y + 5 * z
    solver.Minimize(cost)

    # Constraints
    # Total number of vehicles cannot exceed 1000
    solver.Add(x + y + z <= 1000)

    # Minimum demand for each route
    solver.Add(x >= 300)
    solver.Add(y >= 200)
    solver.Add(z >= 150)

    # Solve the problem
    status = solver.Solve()

    # Check if a solution exists
    if status == pywraplp.Solver.OPTIMAL:
        total_cost = solver.Objective().Value()
        print(int(total_cost))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**  
  - `x`: Number of vehicles allocated to route X (integer, ≥ 0)  
  - `y`: Number of vehicles allocated to route Y (integer, ≥ 0)  
  - `z`: Number of vehicles allocated to route Z (integer, ≥ 0)  

- **Objective and direction:**  
  - Minimize total cost: `3x + 2y + 5z`  

- **Constraints:**  
  - `x + y + z ≤ 1000` (total vehicles cannot exceed 1000)  
  - `x ≥ 300` (minimum 300 vehicles for route X)  
  - `y ≥ 200` (minimum 200 vehicles for route Y)  
  - `z ≥ 150` (minimum 150 vehicles for route Z)  

- **Reported value:**  
  - Minimum total cost in dollars



## SPEC code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    x = solver.IntVar(0, 1000, 'x')  # Vehicles for route X
    y = solver.IntVar(0, 1000, 'y')  # Vehicles for route Y
    z = solver.IntVar(0, 1000, 'z')  # Vehicles for route Z

    # Objective: minimize total cost
    cost = 3 * x + 2 * y + 5 * z
    solver.Minimize(cost)

    # Constraints
    solver.Add(x + y + z <= 1000)  # Total vehicles cannot exceed 1000
    solver.Add(x >= 300)          # Minimum 300 vehicles for route X
    solver.Add(y >= 200)          # Minimum 200 vehicles for route Y
    solver.Add(z >= 150)          # Minimum 150 vehicles for route Z

    # Solve the problem
    status = solver.Solve()

    # Check if a solution exists
    if status != pywraplp.Solver.OPTIMAL:
        print("No Best Solution")
    else:
        print(f"{cost.Value():.0f}")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_fxa_2tzb/main.py", line 32, in <module>
    main()
  File "/tmp/sbx_fxa_2tzb/main.py", line 29, in main
    print(f"{cost.Value():.0f}")
             ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

