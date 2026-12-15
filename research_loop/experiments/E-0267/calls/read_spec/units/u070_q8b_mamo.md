# q8b mamo mamo_easy-408 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 1200000 | CHEAP answer 1200000.0 | SPEC answer None (status re) | THINK right: False

## Problem
A shipping company is planning to allocate resources to four different distribution centers: x1, x2, x3, and x4. These centers are responsible for distributing different types of goods. The cost associated with each unit of resource at the respective centers are \$100, \$200, \$150, and \$250.\n\nThe allocation must adhere to the following constraints due to budgetary and capacity limitations:- The combined resource allocation for centers x1 and x2 cannot exceed 5000 units.- Similarly, the combined resource allocation for centers x3 and x4 cannot exceed 6000 units.- At least 3000 units of resources must be allocated between center x1 and center x3.- At least 4000 units of resources must be allocated between center x2 and center x4.\n\nEach center has specific bounds on resource allocation:\nCenter X1 can receive a minimum of 0 units up to a maximum of 5000 units,\nCenter X2 can receive a minimum of 0 units up to a maximum of 5000 units,\nCenter X3 can receive a minimum of 0 units up to a maximum of 6000 units,\nAnd Center X4 can also receive a minimum of 0 units up to a maximum of 6000 units.\n\nGiven that the allocations for all four distribution centers (x1,x2,x3,and x4) must be in whole numbers due to the indivisible nature of the resources involved in shipping operations:\nWhat is the minimum total cost for optimal distribution considering these constraints? Provide your answer rounded off to the nearest dollar.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

def main():
    # Create the linear solver with SCIP
    solver = pywraplp.Solver.CreateSolver('SCIP')

    if not solver:
        print("SCIP solver not available.")
        return

    # Define decision variables
    x1 = solver.IntVar(0, 5000, 'x1')
    x2 = solver.IntVar(0, 5000, 'x2')
    x3 = solver.IntVar(0, 6000, 'x3')
    x4 = solver.IntVar(0, 6000, 'x4')

    # Objective function: minimize total cost
    # Costs: x1: $100, x2: $200, x3: $150, x4: $250
    cost = 100 * x1 + 200 * x2 + 150 * x3 + 250 * x4
    solver.Minimize(cost)

    # Constraints
    # 1. x1 + x2 <= 5000
    solver.Add(x1 + x2 <= 5000)

    # 2. x3 + x4 <= 6000
    solver.Add(x3 + x4 <= 6000)

    # 3. x1 + x3 >= 3000
    solver.Add(x1 + x3 >= 3000)

    # 4. x2 + x4 >= 4000
    solver.Add(x2 + x4 >= 4000)

    # Solve the problem
    status = solver.Solve()

    # Check if a solution exists
    if status == pywraplp.Solver.OPTIMAL:
        total_cost = solver.Objective().Value()
        print(int(round(total_cost)))
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
x1 = solver.IntVar(0, 5000, 'x1')
x2 = solver.IntVar(0, 5000, 'x2')
x3 = solver.IntVar(0, 6000, 'x3')
x4 = solver.IntVar(0, 6000, 'x4')

# Objective: minimize cost
cost = 100 * x1 + 200 * x2 + 150 * x3 + 250 * x4
solver.Minimize(cost)

# Constraints
solver.Add(x1 + x2 <= 5000)
solver.Add(x3 + x4 <= 6000)
solver.Add(x1 + x3 >= 3000)
solver.Add(x2 + x4 >= 4000)

# Solve the problem
status = solver.Solve()

if status == pywraplp.Solver.OPTIMAL:
    print(int(cost.Value()))
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_ysj4n1my/main.py", line 26, in <module>
    print(int(cost.Value()))
              ^^^^^^^^^^
AttributeError: 'SumArray' object has no attribute 'Value'

