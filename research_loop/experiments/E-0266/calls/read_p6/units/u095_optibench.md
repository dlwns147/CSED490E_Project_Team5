# optibench-516 seed 2 (optibench) group FIXED
gold 147000.0 | CHEAP answer 211000.0 | THINK answer 147000.0

## Problem
A company seeks to deliver an ad with a limited budget, The  Exposure (people/ad or  commercial), Cost for Television Commercial are 20,000 $15,000. For Radio Commercial are 2,000  6,000. Newspaper Ad are 9,000 4,000. The Budget limit $100,000, television time for four commercials, Radio time for 10 commercials, Newspaper space for 7 ads. Resources for no more than 15 commercials and/or ads. How to maximize the exposure people with the budget?

## CHEAP code (no reasoning)
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables
    tv = model.NewIntVar(0, 4, 'tv')
    radio = model.NewIntVar(0, 10, 'radio')
    newspaper = model.NewIntVar(0, 7, 'newspaper')

    # Constraints
    model.Add(tv + radio + newspaper <= 15)
    model.Add(15000 * tv + 6000 * radio + 4000 * newspaper <= 100000)

    # Objective: maximize exposure
    exposure = 20000 * tv + 15000 * radio + 9000 * newspaper
    model.Maximize(exposure)

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(solver.Value(exposure))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## THINK reasoning (1100 tokens)
We need to parse the problem. We have a company delivering an ad with limited budget. They have exposure per ad type, cost per ad type. We have constraints:

- Budget limit $100,000
- Television time for four commercials, Radio time for 10 commercials, Newspaper space for 7 ads. "Resources for no more than 15 commercials and/or ads." That suggests total number of commercials and ads <= 15. Also each type has maximum number of spots: TV <= 4, Radio <= 10, Newspaper <= 7.

We need to maximize exposure (people per ad or commercial). Exposure numbers: For Television Commercial: 20,000? Wait: "Exposure (people/ad or commercial), Cost for Television Commercial are 20,000 $15,000." Possibly they mean exposure 20,000 people per TV commercial, cost $15,000 per TV commercial. For Radio: 2,000 exposure, cost $6,000. Newspaper: 9,000 exposure, cost $4,000. So we have:

- TV: exposure 20,000, cost 15,000, max 4
- Radio: exposure 2,000, cost 6,000, max 10
- Newspaper: exposure 9,000, cost 4,000, max 7

Budget 100,000. Total number <= 15.

We need to maximize exposure.

This is a linear integer programming problem: maximize sum (exposure_i * x_i) subject to cost <= 100,000, sum <= 15, bounds on each variable. x_i integer >= 0.

We need to produce a Python program that uses solver library, prints only objective value or "No Best Solution" if infeasible or unbounded.

We'll use OR-Tools CP-SAT solver. It's good for integer linear.

We'll set up variables x0, x1, x2 for TV, Radio, Newspaper.

Constraints:

- 15000*x0 + 6000*x1 + 4000*x2 <= 100000
- x0 <= 4
- x1 <= 10
- x2 <= 7
- x0 + x1 + x2 <= 15

Also x_i >= 0, integer.

Objective: maximize 20000*x0 + 2000*x1 + 9000*x2

Then solve. If optimum found, print objective value. If infeasible or unbounded, print "No Best Solution".

But note: CP-SAT solver may produce solution but we need to check status. In OR-Tools, we can check solver.StatusName(status) or solver.StatusValue().

We can treat infeasible/unbounded as not optimum. But CP-SAT only deals with bounded integer problems. It will return infeasible if constraints unsatisfiable. Unbounded: if objective can go to infinity. But here bounded by constraints. So we can just check if solver.Optimize() returns a solution. If status is OPTIMAL or FEASIBLE. We'll treat FEASIBLE also as best? Usually we want optimum. If no optimum, maybe unbounded? But we can check if status == cp_model.OPTIMAL or FEASIBLE. If not, print "No Best Solution".

Edge: If no feasible solution, print "No Best Solution". For unbounded, CP-SAT would not return unbounded because constraints bound variables. So we just need to handle infeasible.

We'll produce code:

```
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()
    x_tv = model.NewIntVar(0, 4, 'tv')
    x_radio = model.NewIntVar(0, 10, 'radio')
    x_newspaper = model.NewIntVar(0, 7, 'newspaper')
    model.Add(15000*x_tv + 6000*x_radio + 4000*x_newspaper <= 100000)
    model.Add(x_tv + x_radio + x_newspaper <= 15)
    model.Maximize(20000*x_tv + 2000*x_radio + 9000*x_newspaper)
    solver = cp_model.CpSolver()
    status = solver.Solve(model)
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        print(int(solver.ObjectiveValue()))
    else:
        print('No Best Solution')
if __name__ == '__main__':
    main()
```

But we need to ensure we import cp_model. Also we might need to convert objective value to int. cp_model.ObjectiveValue() returns float. Use int.

Edge: The solver may produce a solution but maybe not optimal due to time limit. But we can set solver parameters to high time limit.

Set solver.parameters.max_time_in_seconds = 30

But not necessary.

Now, check if the objective is integer? Because variables integer, coefficients integer, so objective integer. So int() fine.

Now we need to print only the optimal objective value. So no extra output.

Edge: if the solver returns optimum but the objective value is 0? That would be printed 0. That's fine.

Also we need to ensure we handle unbounded. But unbounded not possible.

But we might want to catch any exception and print "No Best Solution".

Ok.

Let's produce final code.

## THINK code
```python
from ortools.sat.python import cp_model

def main():
    model = cp_model.CpModel()

    # Decision variables: number of TV, radio, and newspaper spots
    tv = model.NewIntVar(0, 4, 'tv')
    radio = model.NewIntVar(0, 10, 'radio')
    newspaper = model.NewIntVar(0, 7, 'newspaper')

    # Budget constraint
    model.Add(15000 * tv + 6000 * radio + 4000 * newspaper <= 100000)

    # Total number of spots constraint
    model.Add(tv + radio + newspaper <= 15)

    # Objective: maximize exposure
    model.Maximize(20000 * tv + 2000 * radio + 9000 * newspaper)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print('No Best Solution')

if __name__ == "__main__":
    main()

```
