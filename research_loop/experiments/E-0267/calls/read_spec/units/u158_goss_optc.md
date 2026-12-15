# goss optc optc-96 seed 1 — CHEAP_RIGHT_SPEC_WRONG
gold 48.0 | CHEAP answer 48.0 | SPEC answer 25.0 (status ok) | THINK right: True

## Problem
Facility Dispersion in a Network

Imagine you are tasked with selecting a set of facilities to maximize their dispersion across a network of five locations (nodes). The goal is to ensure that the selected facilities are as spread out as possible, which is measured by the pairwise distances between them. You must select exactly two facilities out of the five available locations.

Each pair of locations has a specific distance value associated with it, representing how far apart they are. These distances are as follows:

- Distance between Node 0 and Node 1: 24 units  
- Distance between Node 0 and Node 2: 22 units  
- Distance between Node 0 and Node 3: 23 units  
- Distance between Node 0 and Node 4: 21 units  
- Distance between Node 1 and Node 0: 20 units  
- Distance between Node 1 and Node 2: 19 units  
- Distance between Node 1 and Node 3: 19 units  
- Distance between Node 1 and Node 4: 25 units  
- Distance between Node 2 and Node 0: 17 units  
- Distance between Node 2 and Node 1: 20 units  
- Distance between Node 2 and Node 3: 18 units  
- Distance between Node 2 and Node 4: 20 units  
- Distance between Node 3 and Node 0: 25 units  
- Distance between Node 3 and Node 1: 18 units  
- Distance between Node 3 and Node 2: 21 units  
- Distance between Node 3 and Node 4: 24 units  
- Distance between Node 4 and Node 0: 21 units  
- Distance between Node 4 and Node 1: 18 units  
- Distance between Node 4 and Node 2: 15 units  
- Distance between Node 4 and Node 3: 23 units  

Your objective is to maximize the total dispersion, which is the sum of the distances between all pairs of selected facilities. However, there are specific rules governing the selection process:

1. **Selection Constraint**: Exactly two facilities must be selected from the five available locations.  
2. **Pairwise Activation**: A distance between two locations is only counted if both locations are selected as facilities. 
3. **Logical Consistency**: If a pair of locations is selected, the distance between them must be fully accounted for in the total dispersion. Conversely, if either location in a pair is not selected, the distance between them must not contribute to the total dispersion.  

Your task is to determine which two locations to select as facilities to maximize the total dispersion while adhering to the constraints above. The solution must ensure that the selection of facilities is logically consistent and that the total dispersion is calculated accurately based on the pairwise distances provided.

## CHEAP code
```python
from ortools.sat.python import cp_model

def main():
    # Distances (directed)
    distances = {
        (0,1): 24, (0,2): 22, (0,3): 23, (0,4): 21,
        (1,0): 20, (1,2): 19, (1,3): 19, (1,4): 25,
        (2,0): 17, (2,1): 20, (2,3): 18, (2,4): 20,
        (3,0): 25, (3,1): 18, (3,2): 21, (3,4): 24,
        (4,0): 21, (4,1): 18, (4,2): 15, (4,3): 23,
    }

    model = cp_model.CpModel()
    n = 5
    # Decision variables: x[i] == 1 if node i is chosen
    x = [model.NewBoolVar(f'x{i}') for i in range(n)]

    # Exactly two facilities
    model.Add(sum(x) == 2)

    # Auxiliary variables for each pair to count distance only if both chosen
    y = {}
    for i in range(n):
        for j in range(n):
            if i == j: continue
            y[(i,j)] = model.NewBoolVar(f'y_{i}_{j}')
            # y_{ij} <= x_i and y_{ij} <= x_j
            model.Add(y[(i,j)] <= x[i])
            model.Add(y[(i,j)] <= x[j])
            # y_{ij} >= x_i + x_j - 1  (ensures y=1 iff both 1)
            model.Add(y[(i,j)] >= x[i] + x[j] - 1)

    # Objective: maximize sum of distances where both nodes selected
    model.Maximize(sum(distances[(i,j)] * y[(i,j)] for i in range(n) for j in range(n) if i != j))

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print(int(solver.ObjectiveValue()))
    else:
        print("No Best Solution")

if __name__ == "__main__":
    main()

```

## SPEC: the formulation it wrote
**Formulation**

- **Variables and domains**  
  - `x_i ∈ {0,1}` for each node `i = 0…4` (facility selected or not)  
  - `y_{ij} ∈ {0,1}` for each unordered pair `{i,j}` (distance counted or not)  

- **Objective and direction**  
  - Maximize `∑_{i<j} d_{ij} · y_{ij}` (total dispersion)  

- **Constraints**  
  - Exactly two facilities: `∑_{i} x_i = 2`  
  - Activation of distances:  
    - `y_{ij} ≤ x_i`  
    - `y_{ij} ≤ x_j`  
    - `y_{ij} ≥ x_i + x_j – 1`  
  - `y_{ij}` binary for all pairs  

- **Reported value**  
  - Optimal objective value (maximum total dispersion)



## SPEC code
```python
# Python 3 program to solve the facility dispersion problem

from ortools.sat.python import cp_model

# Distance matrix (upper triangular part only)
dist = {
    (0,1): 24, (0,2): 22, (0,3): 23, (0,4): 21,
    (1,2): 19, (1,3): 19, (1,4): 25,
    (2,3): 18, (2,4): 20,
    (3,4): 24
}

nodes = range(5)
pairs = list(dist.keys())

model = cp_model.CpModel()

# Decision variables
x = {i: model.NewBoolVar(f'x[{i}]') for i in nodes}
y = {}
for (i,j) in pairs:
    y[(i,j)] = model.NewBoolVar(f'y[{i},{j}]')

# Exactly two facilities
model.Add(sum(x[i] for i in nodes) == 2)

# Distance activation constraints
for (i,j) in pairs:
    model.Add(y[(i,j)] <= x[i])
    model.Add(y[(i,j)] <= x[j])
    model.Add(y[(i,j)] >= x[i] + x[j] - 1)

# Objective: maximize total dispersion
model.Maximize(sum(dist[(i,j)] * y[(i,j)] for (i,j) in pairs))

solver = cp_model.CpSolver()
status = solver.Solve(model)

if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    print(int(solver.ObjectiveValue()))
else:
    print('No Best Solution')

```

## SPEC stdout / error (tail)
25


