# q8b bwor bwor-BWOR-074 seed 1 — CHEAP_SILENT_WRONG_SPEC_WRONG
gold 2.5 | CHEAP answer 75000.0 | SPEC answer 125000.0 (status ok) | THINK right: False

## Problem
large-scale exam has 50,000 participants, and based on their scores, the answer sheets are marked with A, B, C, D, or E, from highest to lowest. According to historical data from similar exams, the percentage distribution of these five grades is: A: 10%, B: 25%, C: 30%, D: 20%, E: 15%. If a computer is used to sort the answer sheets by recognizing one grade at a time (i.e., each scan can only detect one specific grade), Question: What order of sorting should be used to minimize the total sorting workload?

## CHEAP code
```python
from ortools.linear_solver import pywraplp

# Total number of participants
total_participants = 50000

# Percentage distribution of grades
percentages = {
    'A': 10,
    'B': 25,
    'C': 30,
    'D': 20,
    'E': 15
}

# Convert percentages to actual counts
counts = {grade: int(total_participants * percent / 100) for grade, percent in percentages.items()}

# Grades in order from highest to lowest
grades = list(percentages.keys())

# Objective: minimize the total sorting workload
# The workload is the sum of (number of scans for each grade) * (number of times that grade is scanned)
# We want to minimize the total number of scans, which is the same as minimizing the total workload

# The number of scans for a grade is equal to the number of participants with that grade
# So the total workload is sum(counts[grade] * position), where position is the index (starting from 0) of the grade
# in the sorted order

# We want to find the permutation of grades that minimizes this sum

# Create the solver
solver = pywraplp.Solver.CreateSolver('SCIP')

# Variables: x[i][j] = 1 if grade j is placed in position i, 0 otherwise
num_positions = len(grades)
num_grades = len(grades)
x = {}
for i in range(num_positions):
    for j in range(num_grades):
        x[(i, j)] = solver.IntVar(0, 1, f'x_{i}_{j}')

# Constraint: exactly one grade per position
for i in range(num_positions):
    constraint = solver.Constraint(1, 1, f'one_grade_at_position_{i}')
    for j in range(num_grades):
        constraint.SetCoefficient(x[(i, j)], 1)

# Constraint: exactly one position per grade
for j in range(num_grades):
    constraint = solver.Constraint(1, 1, f'one_position_for_grade_{j}')
    for i in range(num_positions):
        constraint.SetCoefficient(x[(i, j)], 1)

# Objective: minimize sum(counts[grade_j] * i for i, j in positions)
objective = solver.Objective()
for i in range(num_positions):
    for j in range(num_grades):
        objective.SetCoefficient(x[(i, j)], i * counts[grades[j]])

objective.SetMinimization()

# Solve the problem
result_status = solver.Solve()

if result_status == pywraplp.Solver.OPTIMAL:
    # Print the optimal objective value
    print(objective.Value())
else:
    print("No Best Solution")

```

## SPEC: the formulation it wrote


## SPEC code
```python
from ortools.sat.python import cp_model

def main():
    # Constants
    total_participants = 50000
    percentages = {'A': 10, 'B': 25, 'C': 30, 'D': 20, 'E': 15}
    grades = list(percentages.keys())
    participants = {g: int(total_participants * percentages[g] / 100) for g in grades}

    model = cp_model.CpModel()

    # Variables: x[i] is the order of grade i (1 to 5)
    x = {g: model.NewIntVar(1, 5, f'x_{g}') for g in grades}

    # Objective: minimize sum(participants[g] * x[g] for g in grades)
    objective = model.NewIntVar(0, 1000000, 'objective')
    model.Add(objective == sum(participants[g] * x[g] for g in grades))
    model.Minimize(objective)

    # Constraints: x[i] ≠ x[j] for i ≠ j
    for i in range(len(grades)):
        for j in range(i + 1, len(grades)):
            model.Add(x[grades[i]] != x[grades[j]])

    # Solve
    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    if status == cp_model.OPTIMAL:
        print(solver.ObjectiveValue())
    else:
        print("No Best Solution")

if __name__ == '__main__':
    main()

```

## SPEC stdout / error (tail)
125000.0


