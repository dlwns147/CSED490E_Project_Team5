# q4b optibench optibench-96 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 215000.0 | CHEAP answer 215000.0 | SPEC answer None (status re) | THINK right: True

## Problem
A flooring company produces engineered hardwood and vinyl planks. Their sales forecasts show an expected demand of at least 20,000 square foot of hardwood and 10,000 square feet of vinyl planks each week. To satisfy a shipping contract, a total of at least 60,000 square feet of flooring much be shipped each week. Due to a labor shortage issue, no more than 50,000 square feet of hardwood and 30,000  square feet of vinyl  can be produced weekly. If a square foot of hardwood flooring yields a profit of $2.5 and a square foot of vinyl planks produces a $3 profit, how many of each type of flooring should be made weekly to maximize the company's profit?

## CHEAP code
```python
# Import necessary libraries
import sys
from ortools.linear_solver import pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Define variables
    hardwood = solver.NumVar(0, 50000, "Hardwood")
    vinyl = solver.NumVar(0, 30000, "Vinyl")

    # Define the objective function: maximize profit
    objective = solver.Objective()
    objective.SetCoefficient(hardwood, 2.5)
    objective.SetCoefficient(vinyl, 3.0)
    objective.SetMaximization()

    # Add constraints
    # 1. Demand for hardwood
    solver.Add(hardwood >= 20000)
    # 2. Demand for vinyl
    solver.Add(vinyl >= 10000)
    # 3. Total flooring shipped
    solver.Add(hardwood + vinyl >= 60000)
    # 4. Production limits
    solver.Add(hardwood <= 50000)
    solver.Add(vinyl <= 30000)

    # Solve the problem
    result = solver.Solve()

    if result == solver.OPTIMAL:
        # Print the optimal objective value
        print(f"{objective.Value():.2f}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ H $: Number of square feet of hardwood produced weekly, $ 20,000 \leq H \leq 50,000 $
  - $ V $: Number of square feet of vinyl produced weekly, $ 10,000 \leq V \leq 30,000 $

- **Objective and direction:**
  - Maximize profit: $ 2.5H + 3V $

- **Constraints:**
  - Total flooring shipped: $ H + V \geq 60,000 $
  - Hardwood production limit: $ H \leq 50,000 $
  - Vinyl production limit: $ V \leq 30,000 $
  - Minimum demand for hardwood: $ H \geq 20,000 $
  - Minimum demand for vinyl: $ V \geq 10,000 $

- **Reported value:**
  - Maximum profit (in dollars)



## SPEC code
```python
# Import necessary library
from ortools.linear_solver import pywraplp

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
H = solver.NumVar(20000, 50000, 'H')
V = solver.NumVar(10000, 30000, 'V')

# Define the objective function
objective = solver.Objective()
objective.SetObjectiveExpression(2.5 * H + 3 * V)
objective.SetMaximization()

# Define constraints
total_flooring = solver.Constraint(60000, solver.infinity())
total_flooring.SetCoefficient(H, 1)
total_flooring.SetCoefficient(V, 1)

# Hardwood production limit
hardwood_limit = solver.Constraint(0, 50000)
hardwood_limit.SetCoefficient(H, 1)

# Vinyl production limit
vinyl_limit = solver.Constraint(0, 30000)
vinyl_limit.SetCoefficient(V, 1)

# Solve the problem
status = solver.Solve()

# Check solution status and print result
if status == solver.OPTIMAL:
    print(f"{objective.Value()}")
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_kwff_9r1/main.py", line 13, in <module>
    objective.SetObjectiveExpression(2.5 * H + 3 * V)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'Objective' object has no attribute 'SetObjectiveExpression'

