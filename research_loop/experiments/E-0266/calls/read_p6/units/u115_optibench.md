# optibench-240 seed 2 (optibench) group NOT_FIXED_same_wrong
gold 21700.0 | CHEAP answer 14600.0 | THINK answer 14600.0

## Problem
Brooks City has three consolidated high schools, each with a capacity of 1,200 students. The school board has partitioned the city into five busing districts-north, south, east, west, and central-each with different high school student populations. The three schools are located in the central, west, and south districts. Some students must be bused outside their districts, and the school board wants to minimize the total bus distance traveled by these students. The average distances from each district to the three schools and the total student population in each district are as follows: Distance (miles) District Central School, West School, South School, Student Population North 8 11 14 700 South 12 9 0 300 East 9 16 10 900 West 8 0 9 600 Central 0 8 12 500 The school board wants to determine the number of students to bus from each district to each school to minimize the total busing miles traveled.

## CHEAP code (no reasoning)
```python
from ortools.sat.python import cp_model

# Data
districts = ["North", "South", "East", "West", "Central"]
schools = ["Central", "West", "South"]
pop = {"North": 700, "South": 300, "East": 900, "West": 600, "Central": 500}
capacity = 1200

# Distances in miles
dist = {
    ("North", "Central"): 8, ("North", "West"): 11, ("North", "South"): 14,
    ("South", "Central"): 12, ("South", "West"): 9, ("South", "South"): 0,
    ("East", "Central"): 9, ("East", "West"): 16, ("East", "South"): 10,
    ("West", "Central"): 8, ("West", "West"): 0, ("West", "South"): 9,
    ("Central", "Central"): 0, ("Central", "West"): 8, ("Central", "South"): 12,
}

# Build model
model = cp_model.CpModel()

# Variables: number of students from district d to school s
x = {}
for d in districts:
    for s in schools:
        x[(d, s)] = model.NewIntVar(0, pop[d], f'x_{d}_{s}')

# District capacity constraints
for d in districts:
    model.Add(sum(x[(d, s)] for s in schools) == pop[d])

# School capacity constraints
for s in schools:
    model.Add(sum(x[(d, s)] for d in districts) <= capacity)

# Objective: minimize total miles
model.Minimize(sum(dist[(d, s)] * x[(d, s)] for d in districts for s in schools))

# Solve
solver = cp_model.CpSolver()
solver.parameters.max_time_in_seconds = 30.0
status = solver.Solve(model)

if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print(solver.ObjectiveValue())
else:
    print("No Best Solution")

```

## THINK reasoning (676 tokens)
We need to formulate as optimization: minimize total distance traveled by students. Variables: number of students from each district to each school. We have 5 districts (north, south, east, west, central). 3 schools (central, west, south). Student population per district given. Capacity of each school: 1200. Some students must be bused outside their districts. But we need to assign all students to some school? The problem: "The school board wants to determine the number of students to bus from each district to each school to minimize total busing miles traveled." Usually it's a transportation problem: assign all students to schools respecting capacities. Districts may have students assigned to their own school or others. So decision variables x_{d,s} >= 0. Constraint: sum_s x_{d,s} = population of district d. Constraint: sum_d x_{d,s} <= capacity of school s. Since capacity may not be fully used if total students less than total capacity? Total students: 700+300+900+600+500 = 3000. Total capacity: 3*1200=3600. So there is slack capacity. So we need to assign all students, but schools can be underfilled. No constraint requiring full capacity. So objective minimize sum_{d,s} distance(d,s)*x_{d,s}. Distances given. Need to minimize. This is a linear programming problem: minimize linear objective, constraints linear equalities and inequalities, variables continuous nonnegative. Could use linear programming solver. Use scipy.optimize.linprog? But we need to output only objective value. Use SciPy's linprog. But SciPy's linprog may use different algorithm; we need to ensure it can handle. Should be fine. Alternatively use OR-Tools linear solver. Provide code using OR-Tools pywraplp. Let's choose OR-Tools linear solver. Use SCIP or GLOP. We'll use linear solver. Implementation: define solver = pywraplp.Solver.CreateSolver('SCIP') or 'GLOP' if SCIP not available. We'll check if solver is None then fallback. But we can just use 'SCIP' as they said. Provide code accordingly.

Variables: x_{d,s}. We'll map indices. Distances matrix: 5x3. Populations list. Capacities list. Setup constraints. Solve. Check status. If status is OPTIMAL or FEASIBLE? For linear programming, status codes: pywraplp.Solver.OPTIMAL, pywraplp.Solver.FEASIBLE, pywraplp.Solver.INFEASIBLE, pywraplp.Solver.UNBOUNDED. We'll treat FEASIBLE as best? They ask: If the problem has no optimal solution (infeasible or unbounded), print exactly "No Best Solution". So if status not OPTIMAL, print that. If optimal, print objective value with maybe rounding? They said print ONLY the optimal objective value. So just print objective value. No formatting specified. Use print with maybe integer? Objective is distance in miles times students. Distances integer, populations integer, so objective integer. So print integer. Use solver.Objective().Value().

Let's produce code.

Edge cases: We must ensure solver found optimum. Use solver.Solve().

Return.

Let's produce final code.

## THINK code
```python
from ortools.linear_solver import pywraplp

def main():
    # Data
    districts = ["North", "South", "East", "West", "Central"]
    schools   = ["Central", "West", "South"]

    # Distance matrix: rows = districts, columns = schools
    distances = [
        [8, 11, 14],   # North
        [12, 9, 0],    # South
        [9, 16, 10],   # East
        [8, 0, 9],     # West
        [0, 8, 12]     # Central
    ]

    population = [700, 300, 900, 600, 500]      # per district
    capacity   = [1200, 1200, 1200]             # per school

    # Solver
    solver = pywraplp.Solver.CreateSolver('SCIP')
    if solver is None:
        solver = pywraplp.Solver.CreateSolver('GLOP')
    if solver is None:
        print("No Best Solution")
        return

    # Variables: x[d][s] = number of students from district d to school s
    x = {}
    for i, d in enumerate(districts):
        for j, s in enumerate(schools):
            x[(i, j)] = solver.NumVar(0.0, solver.infinity(), f'x_{i}_{j}')

    # Constraints: each district's students must be assigned
    for i in range(len(districts)):
        solver.Add(solver.Sum(x[(i, j)] for j in range(len(schools))) == population[i])

    # Constraints: school capacities (not exceeded)
    for j in range(len(schools)):
        solver.Add(solver.Sum(x[(i, j)] for i in range(len(districts))) <= capacity[j])

    # Objective: minimize total distance
    objective = solver.Objective()
    for i in range(len(districts)):
        for j in range(len(schools)):
            objective.SetCoefficient(x[(i, j)], distances[i][j])
    objective.SetMinimization()

    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(int(objective.Value()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```
