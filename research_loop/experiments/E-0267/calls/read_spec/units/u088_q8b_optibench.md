# q8b optibench optibench-261 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 20.000000000 | CHEAP answer 1600.0 | SPEC answer NBS (status ok) | THINK right: False

## Problem
A bakery produces five types of cakes: C1, C2, C3, C4, and C5. They need to determine the quantities of each cake to produce. The revenue per unit, production time per unit, and ingredient cost per unit for each cake are given in the following Table.

| Cake | Revenue per Unit | Production Time per Unit | Ingredient Cost per Unit |
|------|------------------|--------------------------|--------------------------|
| C1   | $30              | 1 hour                   | $10                      |
| C2   | $40              | 2 hours                  | $15                      |
| C3   | $50              | 3 hours                  | $20                      |
| C4   | $60              | 4 hours                  | $25                      |
| C5   | $70              | 5 hours                  | $30                      |

The bakery has a limited production time of 80 hours. The bakery has a budget of $3000 for ingredient costs. The bakery has a production capacity of 200 units in terms of the number of units it can produce. Due to market demand, the bakery must produce at least 40 units in total. The bakery has a limited production line and can only produce one cake at a time. The bakery wants to maximize the profit efficiency (profit per hour of production time).

## CHEAP code
```python
from ortools.linear_solver import pywraplp

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
# x_i = number of units of cake i to produce
x = [solver.IntVar(0, 200, f'x_{i}') for i in range(5)]

# Objective: Maximize profit per hour (Profit = Revenue - Ingredient Cost)
# Profit per unit = Revenue - Ingredient Cost
profit_per_unit = [30 - 10, 40 - 15, 50 - 20, 60 - 25, 70 - 30]
# Profit per hour = (Revenue - Ingredient Cost) / Production Time
profit_per_hour = [profit_per_unit[i] / time for i, time in enumerate([1, 2, 3, 4, 5])]

# Objective: Maximize the total profit per hour
objective = solver.Objective()
for i in range(5):
    objective.SetCoefficient(x[i], profit_per_hour[i])
objective.SetMaximization()

# Constraints
# 1. Total production time <= 80 hours
total_time = solver.Constraint(0, 80, 'total_time')
for i in range(5):
    total_time.SetCoefficient(x[i], [1, 2, 3, 4, 5][i])

# 2. Total ingredient cost <= $3000
total_ingredient_cost = solver.Constraint(0, 3000, 'total_ingredient_cost')
for i in range(5):
    total_ingredient_cost.SetCoefficient(x[i], [10, 15, 20, 25, 30][i])

# 3. Total units produced <= 200
total_units = solver.Constraint(0, 200, 'total_units')
for i in range(5):
    total_units.SetCoefficient(x[i], 1)

# 4. Total units produced >= 40
total_units.SetBounds(40, 200)

# Solve the problem
status = solver.Solve()

# Check if a solution exists
if status != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
else:
    # Calculate and print the optimal objective value
    print(f"{objective.Value():.2f}")

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define variables
x1 = solver.IntVar(0, solver.infinity(), 'x1')
x2 = solver.IntVar(0, solver.infinity(), 'x2')
x3 = solver.IntVar(0, solver.infinity(), 'x3')
x4 = solver.IntVar(0, solver.infinity(), 'x4')
x5 = solver.IntVar(0, solver.infinity(), 'x5')

# Objective: Maximize profit per hour
# Profit = Revenue - Ingredient Cost
# Profit per hour = (Total Profit) / (Total Production Time)

# Total Profit
total_profit = (30 - 10)*x1 + (40 - 15)*x2 + (50 - 20)*x3 + (60 - 25)*x4 + (70 - 30)*x5

# Total Production Time
total_time = x1 + 2*x2 + 3*x3 + 4*x4 + 5*x5

# Objective function: Maximize profit per hour
# Since maximizing profit per hour is equivalent to maximizing total profit while minimizing total time, we use a trick
# by maximizing total profit and minimizing total time as separate objectives, and use a scalar to combine them.

# Since we can't directly maximize profit per hour, we use a scalar to approximate the ratio
# For simplicity, we'll maximize total profit while keeping total time under 80 hours.

# We can instead maximize total profit under the time constraint and other constraints
# Since profit per hour = total_profit / total_time, we can use the ratio as the objective
# To maximize this, we can use a scalar parameter to represent the ratio and maximize it

# To handle this, we can use a different approach. Since the solver can't directly optimize a ratio,
# we instead maximize total profit under the constraints, and then compute the profit per hour.

# So we'll first maximize total profit under the constraints
# Then, we'll compute the profit per hour from the optimal solution

# Objective: Maximize total profit
objective = solver.Objective()
objective.SetCoefficient(x1, 20)
objective.SetCoefficient(x2, 25)
objective.SetCoefficient(x3, 30)
objective.SetCoefficient(x4, 35)
objective.SetCoefficient(x5, 40)
objective.SetMaximization()

# Constraints
# Total Production Time
solver.Constraint(0, 80, 'total_time').SetCoefficient(x1, 1)
solver.Constraint(0, 80, 'total_time').SetCoefficient(x2, 2)
solver.Constraint(0, 80, 'total_time').SetCoefficient(x3, 3)
solver.Constraint(0, 80, 'total_time').SetCoefficient(x4, 4)
solver.Constraint(0, 80, 'total_time').SetCoefficient(x5, 5)

# Total Ingredient Cost
solver.Constraint(0, 3000, 'total_cost').SetCoefficient(x1, 10)
solver.Constraint(0, 3000, 'total_cost').SetCoefficient(x2, 15)
solver.Constraint(0, 3000, 'total_cost').SetCoefficient(x3, 20)
solver.Constraint(0, 3000, 'total_cost').SetCoefficient(x4, 25)
solver.Constraint(0, 3000, 'total_cost').SetCoefficient(x5, 30)

# Total Production Quantity
solver.Constraint(40, 200, 'total_units').SetCoefficient(x1, 1)
solver.Constraint(40, 200, 'total_units').SetCoefficient(x2, 1)
solver.Constraint(40, 200, 'total_units').SetCoefficient(x3, 1)
solver.Constraint(40, 200, 'total_units').SetCoefficient(x4, 1)
solver.Constraint(40, 200, 'total_units').SetCoefficient(x5, 1)

# Solve the problem
status = solver.Solve()

if status != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
else:
    # Calculate total profit and total time
    total_profit = (30 - 10)*x1.solution_value() + (40 - 15)*x2.solution_value() + (50 - 20)*x3.solution_value() + (60 - 25)*x4.solution_value() + (70 - 30)*x5.solution_value()
    total_time = x1.solution_value() + 2*x2.solution_value() + 3*x3.solution_value() + 4*x4.solution_value() + 5*x5.solution_value()
    
    if total_time == 0:
        print("No Best Solution")
    else:
        profit_per_hour = total_profit / total_time
        print(profit_per_hour)

```

## SPEC stdout / error (tail)
No Best Solution


