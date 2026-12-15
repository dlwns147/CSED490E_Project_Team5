# q4b optibench optibench-240 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 21700.0 | CHEAP answer NBS | SPEC answer None (status re) | THINK right: False

## Problem
Brooks City has three consolidated high schools, each with a capacity of 1,200 students. The school board has partitioned the city into five busing districts-north, south, east, west, and central-each with different high school student populations. The three schools are located in the central, west, and south districts. Some students must be bused outside their districts, and the school board wants to minimize the total bus distance traveled by these students. The average distances from each district to the three schools and the total student population in each district are as follows: Distance (miles) District Central School, West School, South School, Student Population North 8 11 14 700 South 12 9 0 300 East 9 16 10 900 West 8 0 9 600 Central 0 8 12 500 The school board wants to determine the number of students to bus from each district to each school to minimize the total busing miles traveled.

## CHEAP code
```python
import sys
from ortools.linear_solver import pywraplp

def main():
    # Define the problem data
    # Districts: North, South, East, West, Central
    # Schools: Central, West, South
    # Distance from each district to each school (in miles)
    # Student population in each district
    distances = {
        'North': [8, 11, 14],  # Central, West, South
        'South': [12, 9, 0],
        'East': [9, 16, 10],
        'West': [8, 0, 9],
        'Central': [0, 8, 12]
    }
    populations = {
        'North': 700,
        'South': 300,
        'East': 900,
        'West': 600,
        'Central': 500
    }

    # Schools: Central, West, South
    schools = ['Central', 'West', 'South']
    districts = ['North', 'South', 'East', 'West', 'Central']

    # Initialize solver
    solver = pywraplp.Solver.CreateSolver('SCIP')

    # Decision variables: number of students from district i to school j
    x = {}
    for district in districts:
        for school in schools:
            x[(district, school)] = solver.NumVar(0, solver.infinity(), f"x_{district}_{school}")

    # Objective: minimize total busing miles
    objective = solver.Objective()
    for district in districts:
        for school in schools:
            distance = distances[district][schools.index(school)]
            population = populations[district]
            objective.SetCoefficient(x[(district, school)], distance * population)
    objective.SetMinimization()

    # Constraints: total students from each district must equal its population
    for district in districts:
        total_students = solver.NumVar(0, solver.infinity(), f"total_{district}")
        for school in schools:
            solver.Add(total_students == x[(district, school)] + x[(district, school)])
        solver.Add(total_students == populations[district])

    # Constraints: total students at each school must be <= capacity (1200)
    for school in schools:
        total_students = solver.NumVar(0, solver.infinity(), f"total_{school}")
        for district in districts:
            solver.Add(total_students == x[(district, school)] + x[(district, school)])
        solver.Add(total_students <= 1200)

    # Solve the problem
    result_status = solver.Solve()

    if result_status == solver.OPTIMAL:
        print(f"{solver.Objective().Value():.10f}")
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation:**

- **Variables and domains:**  
  Let $ x_{ij} $ be the number of students bused from district $ i $ to school $ j $, where $ i = 1,2,3,4,5 $ (North, South, East, West, Central) and $ j = 1,2,3 $ (Central, West, South).  
  Domain: $ x_{ij} \geq 0 $, integer.

- **Objective and direction:**  
  Minimize total busing miles:  
  $ \text{Minimize } \sum_{i=1}^{5} \sum_{j=1}^{3} \text{distance}_{ij} \cdot x_{ij} $  
  Direction: Minimize.

- **Constraints:**  
  1. Each district's student population is satisfied:  
     $ \sum_{j=1}^{3} x_{ij} = \text{population}_i $ for all $ i = 1,2,3,4,5 $.  
  2. Each school's capacity is not exceeded:  
     $ \sum_{i=1}^{5} x_{ij} \leq 1200 $ for all $ j = 1,2,3 $.  

- **Reported value:**  
  The minimum total busing miles.



## SPEC code
```python
import ortools.linear_solver.pywraplp as pywraplp

# Define the problem
solver = pywraplp.Solver.CreateSolver('SCIP')

# Districts (North, South, East, West, Central)
districts = ['North', 'South', 'East', 'West', 'Central']
# Schools (Central, West, South)
schools = ['Central', 'West', 'South']

# Distance matrix (distance from district to school)
distance = [
    [8, 11, 14],  # North
    [12, 9, 0],   # South
    [9, 16, 10],  # East
    [8, 0, 9],    # West
    [0, 8, 12]    # Central
]

# Student population in each district
population = [700, 300, 900, 600, 500]

# School capacities
capacity = [1200, 1200, 1200]

# Create variables
num_districts = len(districts)
num_schools = len(schools)
x = {}
for i in range(num_districts):
    for j in range(num_schools):
        x[(i, j)] = solver.NumVar(0, solver.INFINITY, f'x_{i}_{j}')

# Objective: minimize total busing miles
objective = solver.Objective()
for i in range(num_districts):
    for j in range(num_schools):
        objective.SetCoefficient(x[(i, j)], distance[i][j])
objective.SetMinimization()

# Constraints: district population
for i in range(num_districts):
    constraint = solver.Constraint(population[i], solver.INFINITY)
    for j in range(num_schools):
        constraint.SetCoefficient(x[(i, j)], 1)

# Constraints: school capacity
for j in range(num_schools):
    constraint = solver.Constraint(0, capacity[j])
    for i in range(num_districts):
        constraint.SetCoefficient(x[(i, j)], 1)

# Solve the problem
status = solver.Solve()

if status == solver.OPTIMAL:
    print(f"{objective.Value()}")
else:
    print("No Best Solution")

```

## SPEC stdout / error (tail)

Traceback (most recent call last):
  File "/tmp/sbx_vx_nkm1x/main.py", line 32, in <module>
    x[(i, j)] = solver.NumVar(0, solver.INFINITY, f'x_{i}_{j}')
                                 ^^^^^^^^^^^^^^^
AttributeError: 'Solver' object has no attribute 'INFINITY'

