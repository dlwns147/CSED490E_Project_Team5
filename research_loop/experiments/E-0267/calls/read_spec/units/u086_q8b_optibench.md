# q8b optibench optibench-240 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 21700.0 | CHEAP answer 14600.0 | SPEC answer 14600.0 (status ok) | THINK right: False

## Problem
Brooks City has three consolidated high schools, each with a capacity of 1,200 students. The school board has partitioned the city into five busing districts-north, south, east, west, and central-each with different high school student populations. The three schools are located in the central, west, and south districts. Some students must be bused outside their districts, and the school board wants to minimize the total bus distance traveled by these students. The average distances from each district to the three schools and the total student population in each district are as follows: Distance (miles) District Central School, West School, South School, Student Population North 8 11 14 700 South 12 9 0 300 East 9 16 10 900 West 8 0 9 600 Central 0 8 12 500 The school board wants to determine the number of students to bus from each district to each school to minimize the total busing miles traveled.

## CHEAP code
```python
from ortools.linear_solver import pywraplp

# Create the linear solver with SCIP
solver = pywraplp.Solver.CreateSolver('SCIP')

# Define the districts and schools
districts = ['North', 'South', 'East', 'West', 'Central']
schools = ['Central', 'West', 'South']

# Distance matrix (miles) from each district to each school
distance = {
    'North': [8, 11, 14],
    'South': [12, 9, 0],
    'East': [9, 16, 10],
    'West': [8, 0, 9],
    'Central': [0, 8, 12]
}

# Student population in each district
student_population = {
    'North': 700,
    'South': 300,
    'East': 900,
    'West': 600,
    'Central': 500
}

# Number of schools
num_schools = len(schools)

# Create variables: x[d][s] = number of students from district d to school s
x = {}
for d in districts:
    for s in schools:
        x[(d, s)] = solver.IntVar(0, solver.infinity(), f"x_{d}_{s}")

# Objective: minimize total bus distance
objective = solver.Objective()
for d in districts:
    for s in schools:
        objective.SetCoefficient(x[(d, s)], distance[d][schools.index(s)])
objective.SetMinimization()

# Constraints: total students from each district must equal its population
for d in districts:
    constraint = solver.Constraint(student_population[d], solver.infinity())
    for s in schools:
        constraint.SetCoefficient(x[(d, s)], 1)

# Constraints: school capacity must not be exceeded
for s in schools:
    constraint = solver.Constraint(0, 1200)
    for d in districts:
        constraint.SetCoefficient(x[(d, s)], 1)

# Solve the problem
status = solver.Solve()

# Print the result
if status == pywraplp.Solver.OPTIMAL:
    print(f"{objective.Value():.2f}")
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.linear_solver import pywraplp

# Define data
districts = ['North', 'South', 'East', 'West', 'Central']
schools = ['Central', 'West', 'South']
distances = {
    'North': [8, 11, 14],
    'South': [12, 9, 0],
    'East': [9, 16, 10],
    'West': [8, 0, 9],
    'Central': [0, 8, 12]
}
student_population = {
    'North': 700,
    'South': 300,
    'East': 900,
    'West': 600,
    'Central': 500
}
school_capacity = 1200

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Create variables
x = {}
for i in districts:
    for j in schools:
        x[(i, j)] = solver.IntVar(0, solver.infinity(), f'x_{i}_{j}')

# Objective function
objective = solver.Objective()
for i in districts:
    for j in schools:
        objective.SetCoefficient(x[(i, j)], distances[i][schools.index(j)])
objective.SetMinimization()

# School capacity constraints
for j in schools:
    constraint = solver.Constraint(0, school_capacity, f'Capacity_{j}')
    for i in districts:
        constraint.SetCoefficient(x[(i, j)], 1)

# District population constraints
for i in districts:
    constraint = solver.Constraint(student_population[i], student_population[i], f'Population_{i}')
    for j in schools:
        constraint.SetCoefficient(x[(i, j)], 1)

# Solve
result_status = solver.Solve()

if result_status != pywraplp.Solver.OPTIMAL:
    print("No Best Solution")
else:
    print(f"{objective.Value()}")

```

## SPEC stdout / error (tail)
14600.0


