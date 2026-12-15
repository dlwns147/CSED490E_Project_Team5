# optibench-567 seed 2 (optibench) group FIXED
gold 990.0 | CHEAP answer 99.0 | THINK answer 990.0

## Problem
A lighting company has access to two types of lights to provide their customers, an LED fixture, and a fluorescence lamp. The LED light uses 5 units of electricity per hour and needs to be changed 3 times a decade. Conversely, the fluorescence lamp uses 8 units of electricity per hour and needs to be changed 4 times a decade. Due to previous installations, at least 30% implemented lights must be fluorescence lamps. If the customer requires at least 300 light fixtures and can use at most 2000 units of electricity, how many of each light should be installed to reduce the total number of light changes?

## CHEAP code (no reasoning)
```python
from ortools.sat.python import cp_model
import sys

model = cp_model.CpModel()

# Decision variables: number of LED and fluorescence lamps
L = model.NewIntVar(0, 10000, 'LED')
F = model.NewIntVar(0, 10000, 'Fluorescence')

# Constraints
model.Add(L + F >= 300)                         # at least 300 fixtures
model.Add(5 * L + 8 * F <= 2000)                # electricity limit
model.Add(F * 10 >= 3 * (L + F))                # at least 30% fluorescence

# Objective: minimize total number of changes (3 per LED per decade, 4 per fluorescence)
# Equivalent to minimizing 3*L + 4*F (scaling by 10 keeps integer)
model.Minimize(3 * L + 4 * F)

solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 30
solver.parameters.num_search_workers = 8

status = solver.Solve(model)

if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
    # Objective value in terms of changes per decade
    obj = solver.ObjectiveValue() / 10.0
    print(obj)
else:
    print("No Best Solution")

```

## THINK reasoning (359 tokens)
We need to formulate optimization: minimize total number of light changes. LED: change 3 times per decade. Fluorescence: 4 times per decade. So objective: minimize 3 * LED + 4 * Fluorescence? Actually number of changes per light? For each LED fixture, need 3 changes per decade. Fluorescence lamp: 4 changes per decade. So objective minimize total changes: 3*LED + 4*FLU. But maybe they want minimize total number of changes across all lights? Yes.

Constraints: at least 30% fluorescence: Fluorescence >= 0.3*(LED+Fluorescence). Also at least 300 fixtures: LED + Fluorescence >= 300. At most 2000 units electricity per hour: 5*LED + 8*Fluorescence <= 2000.

Variables integer? Number of fixtures integer. Use integer programming. Solve with OR-Tools CP-SAT or SCIP. We'll use OR-Tools CP-SAT for integer programming. Print optimal objective value. If infeasible or unbounded, print "No Best Solution".

Edge: unbounded? objective is positive coefficients, so bounded below. So only infeasible may happen. Use solver.Solve().

Implementation: define variables LED, FL. objective = 3*LED + 4*FL. Add constraints.

Let's code. Use cp_model. Solve. If status == cp_model.OPTIMAL or cp_model.FEASIBLE? We'll accept optimal or feasible. But objective is minimization, solver will find optimum. Use cp_model.OPTIMAL. Print objective value as integer.

If infeasible: print message.

We must output only objective value. So print objective value as integer.

Let's implement.

## THINK code
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables: number of LED and Fluorescence lamps
    led = model.NewIntVar(0, 10**6, 'led')
    flu = model.NewIntVar(0, 10**6, 'flu')

    # Objective: minimize total number of light changes
    # LED changes 3 times per decade, Fluorescence changes 4 times per decade
    model.Minimize(3 * led + 4 * flu)

    # Constraint: at least 30% of lights are fluorescence
    model.Add(10 * flu >= 3 * (led + flu))

    # Constraint: at least 300 fixtures
    model.Add(led + flu >= 300)

    # Constraint: at most 2000 units of electricity per hour
    model.Add(5 * led + 8 * flu <= 2000)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        # Print only the optimal objective value
        print(solver.ObjectiveValue())
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
