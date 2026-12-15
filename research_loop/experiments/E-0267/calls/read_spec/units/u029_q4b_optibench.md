# q4b optibench optibench-111 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 19.0 | CHEAP answer 18.333333333333336 | SPEC answer None (status ok) | THINK right: False

## Problem
A company in the middle east delivers their packages to customers on camels and horses. A camel can carry 50 packages while a horse can carry 60 packages. A camel requires 20 units of food while a horse requires 30 units of food. The company needs to deliver at least 1000 packages and they have 450 units of food available. Since horses are not as suited for the hot climate, the number of horses cannot exceed the number of camels. How many of each animal should be used to minimize the total number of animals?

## CHEAP code
```python
# Import required library
from ortools.linear_solver import pywraplp

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
camel = solver.NumVar(0, solver.infinity(), 'camel')
horse = solver.NumVar(0, solver.infinity(), 'horse')

# Objective: minimize total number of animals
solver.Minimize(camel + horse)

# Constraints
# 1. Total packages delivered >= 1000
solver.Add(50 * camel + 60 * horse >= 1000)

# 2. Total food available <= 450
solver.Add(20 * camel + 30 * horse <= 450)

# 3. Number of horses cannot exceed number of camels
solver.Add(horse <= camel)

# Solve the problem
status = solver.Solve()

# Check if solution is optimal
if status == solver.OPTIMAL:
    print(f"{camel.solution_value() + horse.solution_value()}")
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**
  - $ c $: number of camels (integer ≥ 0)
  - $ h $: number of horses (integer ≥ 0)

- **Objective and direction:**
  - Minimize total number of animals: $ c + h $
  - Direction: Minimize

- **Constraints:**
  - Total packages delivered ≥ 1000: $ 50c + 60h \geq 1000 $
  - Total food available ≤ 450: $ 20c + 30h \leq 450 $
  - Number of horses ≤ number of camels: $ h \leq c $
  - Non-negativity: $ c \geq 0, h \geq 0 $

- **Reported value:**
  - Minimum total number of animals (c + h)



## SPEC code
```python
import ortools.linear_solver.pywraplp as pywraplp

def main():
    # Create the solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Create variables
    c = solver.NumVar(0, solver.infinity(), 'c')
    h = solver.NumVar(0, solver.infinity(), 'h')

    # Objective: minimize total number of animals
    solver.Minimize(solver.Sum([c, h]))

    # Constraints
    # 1. Total packages delivered >= 1000
    solver.Add(50 * c + 60 * h >= 1000)

    # 2. Total food available <= 450
    solver.Add(20 * c + 30 * h <= 450)

    # 3. Number of horses <= number of camels
    solver.Add(h <= c)

    # Solve the problem
    status = solver.Solve()

    if status == solver.OPTIMAL:
        print(f"Minimum total number of animals: {int(c.solution_value() + h.solution_value())}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC stdout / error (tail)
Minimum total number of animals: 18


