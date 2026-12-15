# optibench-156 seed 3 (optibench) group FIXED
gold 1840.0 | CHEAP answer 720.0 | THINK answer 1840.0

## Problem
The United Charities annual fund-raising drive is scheduled to take place next week. Donations are collected during the day and night, by telephone, and through personal contact. The average donation resulting from each type of contact is shown in the following Table. The charity group has enough donated gasoline and cars to make at most 300 personal contacts during one day and night combined. The volunteer minutes required to conduct each type of interview are also shown in the Table. The charity has 20 volunteer hours available each day and 40 volunteer hours each night. The chairperson of the fund-raising drive wants to know how many different types of contacts to schedule in a 24-hour period (i.e., 1 day and 1 night) to maximize the total donations.

Table (Average donation and time required for each type of contact):
| Contact Type | Time of Day | Average Donation | Interview Time (min) |
| ------------ | ----------- | ---------------- | -------------------- |
| Phone        | Day         | $2.00 (x_1)      | 6 (x_1)              |
| Phone        | Night       | $3.00 (x_2)      | 5 (x_2)              |
| Personal     | Day         | $4.00 (x_3)      | 15 (x_3)             |
| Personal     | Night       | $7.00 (x_4)      | 12 (x_4)             |

## CHEAP code (no reasoning)
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables (integer)
    x1 = model.NewIntVar(0, 10000, 'x1')  # Phone day
    x2 = model.NewIntVar(0, 10000, 'x2')  # Phone night
    x3 = model.NewIntVar(0, 10000, 'x3')  # Personal day
    x4 = model.NewIntVar(0, 10000, 'x4')  # Personal night

    # Constraints
    # Personal contacts limit
    model.Add(x3 + x4 <= 300)

    # Volunteer time constraints (minutes)
    model.Add(6 * x1 + 5 * x2 + 15 * x3 + 12 * x4 <= 1200)  # Day hours
    model.Add(6 * x1 + 5 * x2 + 15 * x3 + 12 * x4 <= 2400)  # Night hours
    # Note: The above two constraints are equivalent to a single one
    # (since 1200 <= 2400).  The problem statement lists both, so we
    # enforce both separately for clarity.

    # Objective: maximize total donation
    objective = 2 * x1 + 3 * x2 + 4 * x3 + 7 * x4
    model.Maximize(objective)

    # Solve
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(solver.ObjectiveValue())
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```

## THINK reasoning (514 tokens)
We need to write a Python 3 program that models this problem: maximize total donations subject to constraints:

- number of personal contacts at most 300. Wait: "The charity group has enough donated gasoline and cars to make at most 300 personal contacts during one day and night combined." So x3 + x4 <= 300.

- volunteer minutes: 20 volunteer hours each day (1200 minutes) and 40 volunteer hours each night (2400 minutes). So:

Day: 6*x1 + 15*x3 <= 1200
Night: 5*x2 + 12*x4 <= 2400

All variables nonnegative integers? Likely counts of contacts, so integer. We need integer programming. Use OR-Tools CP-SAT or pywraplp. Provide solution objective value.

Also need to handle infeasible/unbounded: print "No Best Solution" if no optimal solution.

Given constraints, feasible.

We will write code using OR-Tools CP-SAT. It's integer solver. Provide objective. Then print objective value.

Edge: we need to maximize donation: 2*x1 + 3*x2 + 4*x3 + 7*x4.

Implement.

Also ensure we handle solver status: if optimum or feasible. If status is OPTIMAL or FEASIBLE? CP-SAT returns status. We'll check.

Return objective value: solver.ObjectiveValue().

We need to output only that number, as integer? Could be fractional? But integer variables, donation coefficients integer, so objective integer.

We can also check for infeasible or unbounded: CP-SAT doesn't have unbounded? If unbounded, solver may return OPTIMAL with infinite? but not typical. We'll just check if status is OPTIMAL or FEASIBLE. But if infeasible, status is INFEASIBLE.

If status is INFEASIBLE, print "No Best Solution".

Also check if status is OPTIMAL or FEASIBLE. For unbounded, CP-SAT would return OPTIMAL? Not sure. But we can treat INFEASIBLE or UNBOUNDED: print message.

But CP-SAT may not support unbounded, but we can check status. Use from ortools.sat.python import cp_model. Use status = solver.StatusName(status). We'll check.

Ok.

Let's produce code. Ensure imports.

Also ensure we don't print other text. Just the value.

Implement.

Edge: variable names: x1, x2, x3, x4.

Let's produce final code.

## THINK code
```python
#!/usr/bin/env python3
from ortools.sat.python import cp_model
import sys

def main():
    model = cp_model.CpModel()

    # Decision variables (number of contacts)
    x1 = model.NewIntVar(0, 1000000, 'x1')  # Phone day
    x2 = model.NewIntVar(0, 1000000, 'x2')  # Phone night
    x3 = model.NewIntVar(0, 1000000, 'x3')  # Personal day
    x4 = model.NewIntVar(0, 1000000, 'x4')  # Personal night

    # Constraints
    model.Add(6 * x1 + 15 * x3 <= 1200)  # Day volunteer minutes
    model.Add(5 * x2 + 12 * x4 <= 2400)  # Night volunteer minutes
    model.Add(x3 + x4 <= 300)            # Max personal contacts

    # Objective: maximize total donation
    model.Maximize(2 * x1 + 3 * x2 + 4 * x3 + 7 * x4)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 30.0  # optional time limit

    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        objective_value = solver.ObjectiveValue()
        # Print as integer if it has no fractional part
        if abs(objective_value - round(objective_value)) < 1e-9:
            print(int(round(objective_value)))
        else:
            print(objective_value)
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
